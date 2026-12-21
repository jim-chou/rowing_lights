"""Take a change from a new worktree to a merged pull request in three calls.

    python common/land.py new NAME                    worktree .claude/worktrees/NAME on branch NAME, from origin/main
    python common/land.py open -m MSG -b BODY FILE...  merge main, commit the files, push, open the PR, print the diff to review
    python common/land.py merge NAME                  wait for checks, merge the PR, clean up, bring main up to date

  new    Run in the main checkout. Also copies the ignored designs/*/report/build/ folders the report build needs.
  open   Run in the worktree. MSG is a file: its first line is also the PR title. With no files it only pushes what
         is already committed. Run it again after fixing a review finding: it reuses the open PR (BODY is then optional).
         It prints every changed file and the diff of the files people write by hand. KiCad files, gerbers, pictures,
         3D models and simulation results are listed but not printed: review those with their own checks (ERC, DRC,
         renders, board_apply.py's list).
  diff   Print that review diff again. With paths, print the diff of those paths only, whatever their type.
  merge  Run in the main checkout, only after the review. It refuses when the worktree has uncommitted or unpushed
         work, a check fails, or GitHub says the PR cannot be merged. Afterwards it copies .perf/runs.jsonl and new
         models/vendor/ files to the main checkout, removes the worktree and the branch, fast-forwards main, and
         rebuilds the report sections there (not the PDF), so that the next new copies current ones. If that
         rebuild fails it only says so: the merge is already done.

It never forces anything and stops at the first problem, saying what is left to do.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

VERSION = "0.2.0"
REFRESH_TIMEOUT = 600   # seconds for the report sections; about 2 with the renders in the cache
MAX_DIFF = 22000   # characters; a longer review diff is cut at a file boundary and the rest is named
NOT_SHOWN = [":(exclude,glob)**/" + p for p in (
    "*.kicad_*", "*.pdf", "*.png", "*.svg", "*.step", "*.wrl", "*.g[a-z][a-z0-9]", "*.gbr", "*.gbrjob", "*.drl",
    "results_*.json", "paths_copper.json", "built_from.json")]


class _HelpFormatter(argparse.RawDescriptionHelpFormatter, argparse.ArgumentDefaultsHelpFormatter):
    pass


def _parse_args(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, epilog=f"Version: {VERSION}", formatter_class=_HelpFormatter)
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("new", help="create a worktree and branch", formatter_class=_HelpFormatter)
    p.add_argument("name", help="worktree folder and branch name")
    p = sub.add_parser("open", help="commit, push, open or update the PR", formatter_class=_HelpFormatter)
    p.add_argument("-m", "--message", metavar="MSG", help="file with the commit message (needed with files)")
    p.add_argument("-b", "--body", metavar="BODY", help="file with the PR description (needed for a new PR)")
    p.add_argument("--no-diff", action="store_true", help="do not print the review diff")
    p.add_argument("files", nargs="*", help="files to commit, by name; deleted files too")
    p = sub.add_parser("diff", help="print the review diff", formatter_class=_HelpFormatter)
    p.add_argument("paths", nargs="*", help="only these paths, including types that are not normally printed")
    p = sub.add_parser("merge", help="merge the reviewed PR and clean up", formatter_class=_HelpFormatter)
    p.add_argument("name", help="branch name")
    p.add_argument("--timeout", type=int, default=480, help="seconds to wait for checks")
    return ap.parse_args(argv)


if __name__ == "__main__":
    import perflog  # noqa: E402
    ARGS = perflog.parse(_parse_args, __file__, VERSION)


def run(*cmd, cwd=None, ok=False):
    """Run a command and return its output. A failure stops the script unless ok is true (then returns None)."""
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        if ok:
            return None
        sys.exit(f"stopped: {' '.join(cmd[:6])} failed ({r.returncode})\n{(r.stdout + r.stderr).strip()[-3000:]}")
    return r.stdout.strip()


def git(*a, **k):
    return run("git", *a, **k)


def main_checkout():
    return Path(git("rev-parse", "--path-format=absolute", "--git-common-dir")).parent


def need_main():
    if Path(git("rev-parse", "--show-toplevel")).resolve() != main_checkout().resolve():
        sys.exit(f"stopped: run this in the main checkout, {main_checkout()}")


def pr_of(branch):
    out = run("gh", "pr", "list", "--head", branch, "--state", "open", "--json", "number,url,headRefOid,mergeable")
    found = json.loads(out)
    return found[0] if found else None


def new(name):
    need_main()
    root = main_checkout()
    git("fetch", "-q", "origin")
    wt = root / ".claude" / "worktrees" / name
    git("worktree", "add", "-q", str(wt), "-b", name, "origin/main")
    n = 0
    for b in root.glob("designs/*/report/build"):
        shutil.copytree(b, wt / b.relative_to(root), dirs_exist_ok=True)
        n += 1
    print(f"{wt.as_posix()} on {name}, from {git('log', '-1', '--format=%h %s', 'origin/main')}; {n} report build folders copied")


def merge_main():
    """Merge origin/main; False if git refuses because of uncommitted changes. Stops on a conflict."""
    if git("merge", "-q", "--no-edit", "origin/main", ok=True) is not None:
        return True
    bad = git("diff", "--name-only", "--diff-filter=U")
    if bad:
        sys.exit("stopped: merging origin/main conflicts in these files. Resolve them, git add them, "
                 f"git commit --no-edit, then run the same open command again:\n{bad}")
    return False


def open_pr(a):
    root = git("rev-parse", "--show-toplevel")
    branch = git("branch", "--show-current")
    if branch in ("", "main"):
        sys.exit("stopped: run this in a worktree on its own branch, not on main")
    for f in (a.message, a.body):
        if f and not Path(f).is_file():
            sys.exit(f"stopped: no file {f}")
    if a.files and not a.message:
        sys.exit("stopped: files to commit need a message file, -m")
    pr = pr_of(branch)
    if not pr and not a.body:
        sys.exit("stopped: a new pull request needs a description file, -b")
    git("fetch", "-q", "origin")
    merged = merge_main()
    if a.files:
        git("add", "--", *a.files)
        if git("diff", "--cached", "--name-only"):   # empty when an earlier run already committed them
            git("commit", "-q", "-F", a.message)
    if not merged and not merge_main():
        sys.exit("stopped: git will not merge origin/main over uncommitted changes:\n" + git("status", "--short"))
    git("push", "-q", "-u", "origin", branch)
    if pr:
        if a.body:
            run("gh", "pr", "edit", str(pr["number"]), "--body-file", a.body)
        print("updated", pr["url"])
    else:
        title = (Path(a.message).read_text(encoding="utf-8").splitlines()[0] if a.message
                 else git("log", "-1", "--no-merges", "--format=%s"))
        print("opened", run("gh", "pr", "create", "--base", "main", "--head", branch, "--title", title,
                            "--body-file", a.body))
    left = git("status", "--short", cwd=root)
    if left:
        print("NOT committed:\n" + left)
    if not a.no_diff:
        show_diff([])


def show_diff(paths):
    base = git("merge-base", "origin/main", "HEAD")
    if paths:
        print(git("diff", base, "HEAD", "--", *paths))
        return
    top = git("rev-parse", "--show-toplevel")
    print(git("diff", "--stat=110", base, "HEAD"))
    shown = git("diff", "--name-only", base, "HEAD", "--", ".", *NOT_SHOWN, cwd=top).splitlines()
    size, rest = 0, []
    for f in shown:
        d = git("diff", base, "HEAD", "--", f, cwd=top)
        if d.rstrip().endswith("differ") and "\nBinary files " in d:
            continue
        if size + len(d) > MAX_DIFF:
            rest.append(f"{f} ({len(d)} characters)")
            continue
        size += len(d)
        print(d)
    hidden = sorted(set(git("diff", "--name-only", base, "HEAD").splitlines()) - set(shown))
    if hidden:
        print(f"\nNot printed, check these with their own tools: {len(hidden)} KiCad or generated files (in the list above)")
    if rest:
        print("\nTOO LONG TO PRINT, still to review with: land.py diff PATH\n  " + "\n  ".join(rest))


def checks(number, timeout):
    """Wait until the PR's checks have finished; stop if one failed. A repository without checks passes."""
    end = time.monotonic() + timeout
    while True:
        out = json.loads(run("gh", "pr", "view", str(number), "--json", "statusCheckRollup,mergeable"))
        roll = out["statusCheckRollup"] or []
        bad = [c.get("name") or c.get("context") for c in roll
               if (c.get("conclusion") or c.get("state") or "") in
               ("FAILURE", "ERROR", "CANCELLED", "TIMED_OUT", "ACTION_REQUIRED", "STARTUP_FAILURE")]
        if bad:
            sys.exit(f"stopped: checks failed: {', '.join(bad)}")
        wait = [c for c in roll if c.get("status", "COMPLETED") != "COMPLETED" or c.get("state") in ("PENDING", "EXPECTED")]
        if not wait and out["mergeable"] == "MERGEABLE":
            return len(roll)
        if out["mergeable"] == "CONFLICTING":
            sys.exit("stopped: the PR conflicts with main; run land.py open in the worktree to merge main")
        if time.monotonic() > end:
            sys.exit(f"stopped: after {timeout} s {len(wait)} checks are unfinished, mergeable is {out['mergeable']}")
        time.sleep(5)


def refresh_sections(root):
    """Rebuild the ignored designs/*/report/build/ folders that new() copies. Never stops the script."""
    cmd = "python report/build.py --all --html-only"
    try:
        r = subprocess.run([sys.executable, "report/build.py", "--all", "--html-only"], cwd=root, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=REFRESH_TIMEOUT)
        err = (r.stdout + r.stderr).strip()[-1000:] if r.returncode else ""
        failed = r.returncode != 0
    except (OSError, subprocess.TimeoutExpired) as e:
        failed, err = True, str(e)
    if failed:
        print(f"LEFT: the report build folders were not refreshed; run {cmd} in the main checkout\n{err}")
    else:
        print("report build folders refreshed")


def merge(name, timeout):
    need_main()
    root = main_checkout()
    git("fetch", "-q", "origin")
    blocks = [b.splitlines() for b in git("worktree", "list", "--porcelain").split("\n\n")]
    wt = next((Path(b[0][9:]) for b in blocks if f"branch refs/heads/{name}" in b), None)
    if wt and wt.resolve() == root.resolve():
        sys.exit(f"stopped: {name} is checked out in the main checkout, not in a worktree")
    if wt and git("status", "--porcelain", cwd=wt):
        sys.exit(f"stopped: {wt} has uncommitted changes:\n" + git("status", "--short", cwd=wt))
    pr = pr_of(name)
    if not pr:
        sys.exit(f"stopped: no open pull request for {name}")
    if git("rev-parse", name) != pr["headRefOid"]:
        sys.exit(f"stopped: the local branch {name} and the pull request are at different commits; run land.py open")
    n = checks(pr["number"], timeout)
    run("gh", "pr", "merge", str(pr["number"]), "--merge", "--match-head-commit", pr["headRefOid"])
    state = json.loads(run("gh", "pr", "view", str(pr["number"]), "--json", "state"))["state"]
    if state != "MERGED":
        sys.exit(f"stopped: {pr['url']} is {state}, not merged; nothing was cleaned up")
    print(f"merged {pr['url']} ({n} checks)")
    git("fetch", "-q", "origin")
    if wt:
        log = wt / ".perf" / "runs.jsonl"
        if log.is_file():
            (root / ".perf").mkdir(exist_ok=True)
            with open(root / ".perf" / "runs.jsonl", "ab") as f:
                f.write(log.read_bytes())
            log.unlink()   # so that a second run cannot copy it twice
        for src in wt.glob("**/models/vendor/**/*"):
            dst = root / src.relative_to(wt)
            if src.is_file() and not dst.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                print("copied", dst.relative_to(root).as_posix())
        if git("worktree", "remove", str(wt), ok=True) is None:
            print(f"LEFT: {wt} could not be removed (a program or shell may be using it)")
    current = False
    if git("branch", "--show-current") != "main":
        print("LEFT: the main checkout is not on main, so it was not brought up to date")
    elif git("merge", "-q", "--ff-only", "origin/main", ok=True) is None:
        print("LEFT: main could not be fast-forwarded (uncommitted changes in the way?)")
    else:
        current = True
    if git("merge-base", "--is-ancestor", name, "origin/main", ok=True) is None:
        print(f"LEFT: branch {name} has commits that are not in origin/main")
    elif git("branch", "-d", name, ok=True) is None:
        print(f"LEFT: local branch {name}")
    if git("ls-remote", "--heads", "origin", name) and git("push", "-q", "origin", "--delete", name, ok=True) is None:
        print(f"LEFT: branch {name} on GitHub")
    if current:
        refresh_sections(root)
    else:
        print("LEFT: the report build folders were not refreshed, because main is not up to date")
    print("main checkout:", git("log", "-1", "--format=%h %s"), "|", git("status", "--short") or "clean")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    with perflog.run(__file__, VERSION) as rec:
        rec.work["command"] = ARGS.cmd
        if ARGS.cmd == "new":
            new(ARGS.name)
        elif ARGS.cmd == "open":
            rec.work["files"] = len(ARGS.files)
            open_pr(ARGS)
        elif ARGS.cmd == "diff":
            show_diff(ARGS.paths)
        else:
            merge(ARGS.name, ARGS.timeout)
