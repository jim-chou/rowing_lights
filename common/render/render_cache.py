"""Finished renders, shared by every worktree of this repository. A helper for run.py, not a program.

Each entry is a folder named by the hash of the render's inputs, holding the images, the wall maps and
entry.json (figures, run times and the SHA-1 of every file). The entries live in the main checkout's
report/build/render_cache/, which git ignores; a worktree finds it through git's common directory.

Several sessions may use it at once: an entry is written to a temporary folder and renamed into place,
and one that is missing, half removed or damaged reads as None, so the caller renders as usual. Nothing
here raises for a cache that cannot be read or written: it warns, and the render goes on without it.
Standard library only.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KEEP = 40                  # entries kept, most recently used first; about 4 MB each
STALE_TMP_S = 24 * 3600    # a temporary folder this old was left by an interrupted run


def main_checkout():
    """The main checkout's root, from any worktree; this checkout's own root if git cannot say."""
    try:
        r = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=ROOT,
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=10, check=True)
        common = Path(r.stdout.strip())
        return common.parent if common.name == ".git" else ROOT
    except (OSError, subprocess.SubprocessError):
        return ROOT


def default_folder():
    """The main checkout's cache folder."""
    return main_checkout() / "report" / "build" / "render_cache"


def touch(folder, key):
    """Mark an entry as used now, for prune()."""
    try:
        os.utime(Path(folder) / key / "entry.json")
    except OSError:
        pass


def load(folder, key):
    """(files as {name: bytes}, record) of an entry, or None if it is missing or damaged."""
    entry = Path(folder) / key
    if not entry.exists():
        return None
    try:
        record = json.loads((entry / "entry.json").read_text(encoding="utf-8"))
        files = {name: (entry / name).read_bytes() for name in record["sha1"]}
        bad = [name for name, data in files.items() if hashlib.sha1(data).hexdigest() != record["sha1"][name]]
        if bad or not files or not {"figures", "rendered", "seconds"} <= record.keys():
            raise ValueError(f"wrong content: {', '.join(bad) or 'entry.json'}")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        print(f"render cache: entry {key[:10]} not usable ({err}); rendering again", file=sys.stderr)
        return None
    touch(folder, key)
    return files, record


def store(folder, key, files, record):
    """Write an entry, replacing one that is there, then prune. Returns True if it was written."""
    folder = Path(folder)
    tag = f"{os.getpid()}-{uuid.uuid4().hex[:8]}"
    tmp, old = folder / f"tmp-{tag}", folder / f"tmp-{tag}-old"
    try:
        tmp.mkdir(parents=True)
        for name, data in files.items():
            (tmp / name).write_bytes(data)
        record = dict(record, sha1={name: hashlib.sha1(data).hexdigest() for name, data in files.items()})
        (tmp / "entry.json").write_text(json.dumps(record, indent=1, ensure_ascii=False), encoding="utf-8")
        if (folder / key).exists():
            os.replace(folder / key, old)
        os.replace(tmp, folder / key)
        return True
    except OSError as err:      # for example: another session has just written or is reading the same entry
        print(f"render cache: entry {key[:10]} not written ({err})", file=sys.stderr)
        return False
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
        shutil.rmtree(old, ignore_errors=True)
        prune(folder)


def prune(folder, keep=KEEP):
    """Remove all but the `keep` most recently used entries, and temporary folders left behind."""
    entries = []
    try:
        for p in Path(folder).iterdir():
            try:
                if p.name.startswith("tmp-"):
                    if time.time() - p.stat().st_mtime > STALE_TMP_S:
                        shutil.rmtree(p, ignore_errors=True)
                elif p.is_dir():
                    f = p / "entry.json"
                    entries.append(((f if f.exists() else p).stat().st_mtime, p))
            except OSError:
                pass
    except OSError:
        return
    for _, p in sorted(entries, key=lambda e: e[0], reverse=True)[keep:]:
        shutil.rmtree(p, ignore_errors=True)
