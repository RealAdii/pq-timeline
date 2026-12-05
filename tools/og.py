"""Open Graph images, 1200x630 PNG, drawn in Chrome from tools/og.html. Called by prerender.py.

specs is {"assets/og/chains/bitcoin.png": {"title", "text", "logos"}}. An image is redrawn only when its
spec or the template changed (tools/og-cache.json keeps a hash per file), or the file is missing.
Images are reduced to a small palette to keep each one well under 80 KB.
"""
import hashlib, json, os, socket, subprocess, sys, tempfile, time
from PIL import Image

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CACHE = "tools/og-cache.json"


def _hash(spec):
    tpl = open("tools/og.html", "rb").read() + open("style.css", "rb").read()
    return hashlib.sha256(tpl + json.dumps(spec, sort_keys=True).encode()).hexdigest()[:16]


def compress(src, dst):
    im = Image.open(src).convert("RGB")
    if im.size != (1200, 630): im = im.resize((1200, 630), Image.LANCZOS)
    for colors in (128, 64, 32):
        im.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(dst, optimize=True)
        if os.path.getsize(dst) <= 80_000: break


def render(specs, port=4398):
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    todo = {p: s for p, s in specs.items() if cache.get(p) != _hash(s) or not os.path.exists(p)}
    for p in list(cache):   # forget images no page uses, and delete the files
        if p not in specs:
            if os.path.exists(p): os.remove(p)
            del cache[p]
    if not todo:
        json.dump(cache, open(CACHE, "w"), indent=0, sort_keys=True); return 0
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ab = lambda *a: subprocess.run(["agent-browser", "--session", "og", *a], capture_output=True, text=True)
    try:
        for _ in range(50):
            try: socket.create_connection(("127.0.0.1", port), .2).close(); break
            except OSError: time.sleep(.1)
        ab("--executable-path", CHROME, "open", f"http://127.0.0.1:{port}/tools/og.html")
        ab("set", "viewport", "1200", "630")
        ab("wait", "300")
        tmp = os.path.join(tempfile.mkdtemp(), "og.png")
        for p, s in todo.items():
            r = ab("eval", f"draw({json.dumps(s)})").stdout
            if "ok" not in r: raise SystemExit(f"og: {p} did not draw ({r.strip()[:200]})")
            ab("screenshot", tmp)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            compress(tmp, p)
            cache[p] = _hash(s)
    finally:
        ab("close"); srv.terminate()
    json.dump(cache, open(CACHE, "w"), indent=0, sort_keys=True)
    return len(todo)


def size(p):
    with Image.open(p) as im: return (*im.size, os.path.getsize(p))
