"""The "Changes" list: from the git history of data.js and infra.js, the date of each change and which rows it touched.

Only row facts count. The `category` field (added for the hub pages) and the top-level `checked` date are ignored,
so a change to them alone is not listed. Newest first. Returns [] when git is not available.
"""
import json, os, subprocess, tempfile

IGNORE = {"category"}


def _load(sha, path):
    """The rows of data.js or infra.js at a commit, as {id: row}. None if the file did not exist."""
    r = subprocess.run(["git", "show", f"{sha}:{path}"], capture_output=True, text=True)
    if r.returncode: return None
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(r.stdout); tmp = f.name
    try:
        out = subprocess.run(["node", "-e", "global.window={};require(process.argv[1]);const v=window.READINESS||window.INFRA;"
                              "console.log(JSON.stringify(v.chains||v.items))", tmp], capture_output=True, text=True)
        rows = json.loads(out.stdout)
    finally:
        os.remove(tmp)
    return {c["id"]: {k: v for k, v in c.items() if k not in IGNORE} for c in rows}


def _diff(old, new):
    old = old or {}
    added = [new[i]["name"] for i in new if i not in old]
    removed = [old[i]["name"] for i in old if i not in new]
    changed = [new[i]["name"] for i in new if i in old and new[i] != old[i]]
    return added, changed, removed


def changes():
    try:
        log = subprocess.run(["git", "log", "--format=%H %ad", "--date=short", "--", "data.js", "infra.js"],
                             capture_output=True, text=True, check=True).stdout.split("\n")
    except Exception:
        return []
    entries = []   # per commit, newest first: (day, first_version_counts or None, changed names)
    for line in filter(None, log):
        sha, day = line.split()
        first, names = {}, []
        for path, kind in (("data.js", "chains"), ("infra.js", "companies")):
            new = _load(sha, path)
            if new is None: continue
            old = _load(sha + "^", path)
            if old is None: first[kind] = len(new); continue
            a, c, r = _diff(old, new)
            names += [f"added {x}" for x in a] + c + [f"removed {x}" for x in r]
        entries.append((day, first, names))
    out = []   # one line per day for edits, one for a first version; newest first
    for day in dict.fromkeys(e[0] for e in entries):
        names = []
        for d, _, ns in entries:
            if d == day: names += [n for n in ns if n not in names]
        if names: out.append({"date": day, "rows": names, "text": _and(names)})
        firsts = [f for d, f, _ in entries if d == day and f]
        if firsts:
            f = {k: v for x in firsts for k, v in x.items()}
            out.append({"date": day, "rows": [], "text": "first version: " + _and([f"{v} {k}" for k, v in f.items()])})
    return out


def _and(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    for x in changes(): print(x["date"], x["text"])
