"""Performance log: each run of a repository script appends one JSON line to <repo root>/.perf/runs.jsonl.

Standard library only; works under the main .venv, .venv-cad and KiCad's Python 3.11 (Windows, and
Linux or macOS). It is a helper, not a program. A script uses it only when it runs as __main__: after
it has parsed its arguments (so --help and --version never log) and before its heavy imports, because
the clock starts when this module is imported:

    if __name__ == "__main__":
        sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
        import perflog  # noqa: E402  (starts the clock)
        ARGS = perflog.parse(_parse_args, __file__, VERSION)   # a refused command line is logged too

    import numpy as np          # heavy imports come after
    ...

    if __name__ == "__main__":
        with perflog.run(__file__, VERSION) as rec:
            rec.work["cases"] = len(cases)     # what sizes the job
            rec.add_file(path)                 # name and size, listed in work["inputs"]
            rec.phase("load")                  # ends the phase before, if any, and starts this one
            ...
            rec.phase("compute")
            ...

Each record has: ts (start, ISO 8601 with UTC offset), script (path from the repo root), version,
args (sys.argv[1:]), wall_s, cpu_s (from this module's import; this process only, not its children),
peak_rss_mb (this process), phases (name -> wall seconds; "startup" is added when the heavy imports
before run() took 0.05 s or more), work, exit, host, and commit (git HEAD) with dirty: true when
`git status --porcelain` lists anything. exit is 0, the SystemExit code (1 for sys.exit("text"), with
the text in "error"), or "error" for an exception or KeyboardInterrupt, with a short message in
"error"; the exception is re-raised after recording. If the log cannot be written, one warning line
goes to stderr and the script carries on. Set the environment variable PERFLOG=0 to turn logging off.

parse() runs the script's argument parser: when it refuses the command line (argparse exits with code 2),
it writes a record with that exit code and argparse's message in "error", then exits as before; --help
and --version (exit 0) are not recorded.
"""
import json
import os
import platform
import subprocess
import sys
import threading
import time
from datetime import datetime

VERSION = "0.2.0"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, ".perf", "runs.jsonl")

_T0 = time.perf_counter()
_CPU0 = time.process_time()
_TS = datetime.now().astimezone().isoformat(timespec="seconds")
_STARTUP_MIN_S = 0.05
_GIT_TIMEOUT_S = 3
_used = False   # the first run() in a process starts from the import; any later one from its own creation


def _warn(err):
    try:
        msg = f"{type(err).__name__}: {err}".replace("\r", " ").replace("\n", " ")
        print(f"perflog: run not recorded ({msg[:200]})", file=sys.stderr)
    except Exception:
        pass


def _rel(path):
    """Path from the repo root with forward slashes, or the absolute path if it is outside the repo."""
    p = os.path.abspath(os.fspath(path))
    try:
        rel = os.path.relpath(p, ROOT)
    except ValueError:          # another drive
        rel = p
    if rel == ".." or rel.startswith(".." + os.sep):
        rel = p
    return rel.replace("\\", "/")


def _peak_rss_mb():
    if os.name == "nt":
        import ctypes
        from ctypes import wintypes

        class _Counters(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                        ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                        ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]

        kernel32 = ctypes.WinDLL("kernel32")    # a private instance: its prototypes change nothing elsewhere
        kernel32.GetCurrentProcess.restype = wintypes.HANDLE
        kernel32.GetCurrentProcess.argtypes = []
        try:
            get_info = kernel32.K32GetProcessMemoryInfo
        except AttributeError:
            get_info = ctypes.WinDLL("psapi").GetProcessMemoryInfo
        get_info.argtypes = [wintypes.HANDLE, ctypes.POINTER(_Counters), wintypes.DWORD]
        get_info.restype = wintypes.BOOL
        counters = _Counters()
        counters.cb = ctypes.sizeof(_Counters)
        if not get_info(kernel32.GetCurrentProcess(), ctypes.byref(counters), counters.cb):
            return None
        return round(counters.PeakWorkingSetSize / 2 ** 20, 1)
    import resource
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return round(peak / (2 ** 20 if sys.platform == "darwin" else 2 ** 10), 1)   # bytes on macOS, KiB elsewhere


def _git(*args):
    kw = {"creationflags": 0x08000000} if os.name == "nt" else {}    # CREATE_NO_WINDOW
    done = subprocess.run(("git",) + args, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, timeout=_GIT_TIMEOUT_S,
                          env=dict(os.environ, GIT_OPTIONAL_LOCKS="0"), **kw)
    if done.returncode:
        raise OSError(f"git {args[0]} returned {done.returncode}")
    return done.stdout.decode("utf-8", "replace")


def _context(out):
    """Host and git facts, gathered in a background thread while the script works."""
    try:
        out["host"] = {"name": platform.node(), "os": platform.platform(), "cpus": os.cpu_count(),
                       "python": platform.python_version(), "executable": sys.executable}
    except Exception:
        pass
    try:
        head = _git("rev-parse", "HEAD").strip()
    except Exception:
        return
    if not head:
        return
    out["commit"] = head
    try:
        if _git("status", "--porcelain").strip():
            out["dirty"] = True
    except Exception:
        pass


def _jsonable(obj):
    """json.dumps default: numpy scalars and arrays, paths, sets; anything else as its str()."""
    for name in ("item", "tolist"):
        if hasattr(obj, name):
            try:
                return getattr(obj, name)()
            except Exception:
                pass
    if isinstance(obj, os.PathLike):
        return os.fspath(obj).replace("\\", "/")
    if isinstance(obj, (set, frozenset, tuple)):
        return list(obj)
    return str(obj)


class Run:
    """One run of a script. Use it as a context manager (see run()); it writes the record on exit."""

    def __init__(self, script, version):
        global _used
        self.script = script
        self.version = version
        self.work = {}
        self.phases = {}
        self._phase = None
        self._phase_t = None
        self._ctx = {}
        self.error = None       # a message for the record when the exit itself carries none
        self._thread = None
        self._enabled = os.environ.get("PERFLOG", "").strip().lower() not in ("0", "off", "no", "false")
        now = time.perf_counter()
        if _used:
            self._t0, self._cpu0, self._ts = now, time.process_time(), \
                datetime.now().astimezone().isoformat(timespec="seconds")
        else:
            self._t0, self._cpu0, self._ts = _T0, _CPU0, _TS
            if now - _T0 >= _STARTUP_MIN_S:
                self.phases["startup"] = now - _T0
        _used = True

    def phase(self, name):
        """End the current phase, if any, and start the phase `name` (None just ends the current one).
        A name used again adds to its time."""
        try:
            now = time.perf_counter()
            if self._phase is not None:
                self.phases[self._phase] = self.phases.get(self._phase, 0.0) + now - self._phase_t
            self._phase, self._phase_t = name, now
        except Exception:
            pass

    def add_file(self, path, key="inputs"):
        """List a file's name (from the repo root) and size in bytes under work[key]."""
        try:
            p = os.path.abspath(os.fspath(path))
            size = os.path.getsize(p) if os.path.isfile(p) else None
            self.work.setdefault(key, []).append({"name": _rel(p), "bytes": size})
        except Exception:
            pass

    def __enter__(self):
        if self._enabled:
            try:
                self._thread = threading.Thread(target=_context, args=(self._ctx,), daemon=True)
                self._thread.start()
            except Exception:
                self._thread = None
        return self

    def __exit__(self, etype, exc, tb):
        if self._enabled:
            try:
                self._write(etype, exc)
            except Exception as err:
                _warn(err)
        return False    # never swallow the script's exception

    def _write(self, etype, exc):
        wall = time.perf_counter() - self._t0
        cpu = time.process_time() - self._cpu0
        self.phase(None)
        error = None
        if etype is None:
            code = 0
        elif issubclass(etype, SystemExit):
            c = exc.code if exc is not None else None
            if c is None:
                code = 0
            elif isinstance(c, int):
                code = int(c)
            else:
                code, error = 1, str(c)
        else:
            text = str(exc) if exc is not None else ""
            code, error = "error", etype.__name__ + (f": {text}" if text else "")
        try:
            rss = _peak_rss_mb()
        except Exception:
            rss = None
        rec = {"ts": self._ts, "script": _rel(self.script), "version": self.version, "args": list(sys.argv[1:]),
               "wall_s": round(wall, 3), "cpu_s": round(cpu, 3), "peak_rss_mb": rss,
               "phases": {k: round(v, 3) for k, v in self.phases.items()}, "work": self.work, "exit": code}
        if error is None and self.error:
            error = self.error
        if error is not None:
            rec["error"] = " ".join(error.split())[:200]
        if self._thread is not None:
            self._thread.join(timeout=2 * _GIT_TIMEOUT_S + 1)
        ctx = dict(self._ctx)
        for key in ("host", "commit", "dirty"):
            if key in ctx:
                rec[key] = ctx[key]
        line = json.dumps(rec, default=_jsonable) + "\n"
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        with open(LOG, "a", encoding="utf-8", newline="\n") as f:
            f.write(line)


def run(script, version):
    """The record for one run of `script` (pass __file__) at `version`:  with run(__file__, VERSION) as rec: ..."""
    return Run(script, version)


class _Tee:
    """Passes writes on to a stream and keeps a copy of the text."""

    def __init__(self, stream):
        self.stream, self.text = stream, []

    def write(self, data):
        try:
            self.text.append(str(data))
        except Exception:
            pass
        return self.stream.write(data)

    def __getattr__(self, name):
        return getattr(self.stream, name)


def parse(parse_args, script, version):
    """Return parse_args(). If it exits with a nonzero code (argparse refusing the command line), record the
    run with that code and the message it printed, then exit the same way. Exit 0 (--help, --version) is not
    recorded."""
    stderr = sys.stderr
    tee = _Tee(stderr) if stderr is not None else None
    if tee is not None:
        sys.stderr = tee
    try:
        return parse_args()
    except SystemExit as exc:
        if exc.code not in (None, 0):
            rec = Run(script, version)
            if tee is not None:
                msg = "".join(tee.text).strip().splitlines()
                rec.error = msg[-1] if msg else None
            rec.work["refused"] = "arguments"
            with rec:
                raise
        raise
    finally:
        if tee is not None and sys.stderr is tee:
            sys.stderr = stderr
