#!/usr/bin/env python3
"""Write the agent-readable copies of the site. Run from site/: python3 tools/prerender.py

The page is drawn by app.js. This opens it in Chrome, saves the drawn HTML back into
index.html (so readers that never run JavaScript see every row), and writes index.md,
llms.txt, llms-full.txt and data.json from the same data. app.js redraws the rows on load,
so running this again on its own output is safe.
"""
import json, os, re, subprocess, sys, time, socket, html as H
from datetime import date

SITE = "https://pqailivestatus.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 4399
os.chdir(ROOT)

srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try: socket.create_connection(("127.0.0.1", PORT), .2).close(); break
        except OSError: time.sleep(.1)
    ab = lambda *a: subprocess.run(["agent-browser", "--session", "prerender", *a], capture_output=True, text=True)
    ab("--executable-path", CHROME, "open", f"http://127.0.0.1:{PORT}/")
    ab("wait", "800")
    js = """JSON.stringify((() => {
      const d = document.documentElement.cloneNode(true);
      d.querySelectorAll('[role=tabpanel]').forEach(p => p.removeAttribute('hidden'));   // both lists readable without JS
      d.querySelectorAll('.copy').forEach(b => b.classList.remove('away'));
      return { html: '<!doctype html>\\n' + d.outerHTML, chains: PQ.md('chains'), infra: PQ.md('infrastructure'),
               data: { chains: READINESS, infrastructure: INFRA } };
    })())"""
    out = ab("eval", js).stdout.strip()
    ab("close")
finally:
    srv.terminate()

v = json.loads(out)
v = json.loads(v) if isinstance(v, str) else v
R, I = v["data"]["chains"], v["data"]["infrastructure"]
shown = re.findall(r'<details class="chain" id="([^"]+)"', v["html"])   # the order the page shows
byid = {c["id"]: c for c in R["chains"]} | {"infra-" + c["id"]: c for c in I["items"]}
chains_shown = [byid[i] for i in shown if not i.startswith("infra-")]
infra_shown = [byid[i] for i in shown if i.startswith("infra-")]
checked = max(R["checked"], I["checked"])
built = date.today().isoformat()   # when the files last changed; "checked" is when the facts were checked

# JSON-LD: what the page is, who made it, where the data lives
ld = {
  "@context": "https://schema.org",
  "@graph": [
    {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Post-quantum readiness tracker",
     "author": {"@id": SITE + "/#adithya"}},
    {"@type": "Person", "@id": SITE + "/#adithya", "name": "Adithya", "url": "https://x.com/adiihq", "sameAs": ["https://x.com/adiihq"]},
    {"@type": "Dataset", "@id": SITE + "/#dataset", "url": SITE + "/",
     "name": "Post-quantum readiness of blockchains and crypto infrastructure",
     "description": f"When each of {len(R['chains'])} blockchains and {len(I['items'])} infrastructure companies (exchanges, custodians, wallets, banks, big tech) goes post-quantum: what is live today, the official target dates, and sources for each.",
     "keywords": ["post-quantum", "quantum readiness", "quantum resistant blockchain", "post-quantum cryptography", "Bitcoin quantum", "Ethereum quantum", "crypto exchanges post-quantum"],
     "creator": {"@id": SITE + "/#adithya"}, "dateModified": built, "isAccessibleForFree": True,
     "license": "https://creativecommons.org/licenses/by/4.0/",
     "distribution": [
       {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": SITE + "/data.json"},
       {"@type": "DataDownload", "encodingFormat": "text/markdown", "contentUrl": SITE + "/index.md"}]},
    {"@type": "ItemList", "name": "Blockchains, in the order shown", "numberOfItems": len(R["chains"]),
     "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c["name"], "url": f"{SITE}/chains/{c['id']}/"}
                         for i, c in enumerate(chains_shown)]},
  ]}
page = re.sub(r'\n?<script type="application/ld\+json">.*?</script>', "", v["html"], flags=re.S)
page = page.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>\n</head>", 1)
page = re.sub(r"\s*</body>\s*</html>\s*$", "\n</body></html>\n", page)   # the browser adds a newline each run
open("index.html", "w").write(page)

intro = f"""# Post-quantum readiness tracker

When each blockchain and each piece of crypto infrastructure goes post-quantum: what is live today, the official target dates, and a source for every row.

- Website: {SITE}/
- Data as JSON: {SITE}/data.json
- Checked: {checked}
- A personal project by Adithya (https://x.com/adiihq). Corrections: DM on X.
- Colours on the site: green means live now or officially targeted by the end of March 2027, red means later or no date.
"""
full = intro + "\n" + v["chains"].replace("# ", "## ", 1) + "\n\n" + v["infra"].replace("# ", "## ", 1) + "\n"
open("index.md", "w").write(full)
open("llms-full.txt", "w").write(full)
open("llms.txt", "w").write(f"""# Post-quantum readiness tracker

> When {len(R['chains'])} blockchains and {len(I['items'])} infrastructure companies go post-quantum: what is live today, the official target dates, and sources. Checked {checked}. A personal project by Adithya (https://x.com/adiihq).

Every row has a status, a date and at least one source link. Dates are the ones each project or company has published; no date means none was found.

## Data
- [Everything as Markdown]({SITE}/index.md): both lists in full, with sources
- [Everything as JSON]({SITE}/data.json): the raw data behind the page
- [Full text for LLMs]({SITE}/llms-full.txt): same as index.md

## Pages
- [Chains, all on one timeline]({SITE}/): {", ".join(c["name"] for c in chains_shown)}
- [Infrastructure]({SITE}/infrastructure/): {", ".join(c["name"] for c in infra_shown)}
- [FAQ]({SITE}/faq/): short answers generated from the data

## One page per chain
""" + "".join(f"- [Is {c['name']} quantum safe?]({SITE}/chains/{c['id']}/) ([Markdown]({SITE}/chains/{c['id']}.md))\n" for c in chains_shown))
json.dump({"site": SITE + "/", "checked": checked, "author": {"name": "Adithya", "url": "https://x.com/adiihq"},
           "license": "CC BY 4.0", "chains": R, "infrastructure": I}, open("data.json", "w"), ensure_ascii=False, indent=1)
open("sitemap.xml", "w").write(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE}/</loc><lastmod>{built}</lastmod></url>
  <url><loc>{SITE}/index.md</loc><lastmod>{built}</lastmod></url>
  <url><loc>{SITE}/llms.txt</loc><lastmod>{built}</lastmod></url>
  <url><loc>{SITE}/data.json</loc><lastmod>{built}</lastmod></url>
  <url><loc>{SITE}/infrastructure/</loc><lastmod>{built}</lastmod></url>
  <url><loc>{SITE}/faq/</loc><lastmod>{built}</lastmod></url>
""" + "".join(f"  <url><loc>{SITE}/chains/{c['id']}/</loc><lastmod>{built}</lastmod></url>\n" for c in chains_shown) + """</urlset>
""")
# The checks a reader would do by eye. Run with --check URL to run them on the live site.
def check(page, md, where):
    import html as H
    text = H.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", "", page, flags=re.S)))
    bad = []
    rows = page.count('<details class="chain"')
    if rows != len(R["chains"]) + len(I["items"]): bad.append(f"{rows} rows, expected {len(R['chains']) + len(I['items'])}")
    for c in R["chains"] + I["items"]:
        if c["name"] not in text: bad.append("missing name " + c["name"])
        if not any(l["url"] in page for l in c["links"]): bad.append("no source for " + c["name"])
        if c["name"] not in md: bad.append("index.md missing " + c["name"])
    for ch in "\u2014\u2013": 
        if ch in text or ch in md: bad.append("dash found")
    if re.search(r"needs JavaScript", text): bad.append("noscript claim")
    for leak in [r"\*\*\w", r"\]\(http", r"^#+ ", r"\| ---"]:
        if re.search(leak, text, re.M): bad.append("leaked markdown " + leak)
    print(f"{where}: {rows} rows, " + ("all checks pass" if not bad else "FAILED: " + "; ".join(bad)))
    return not bad
ok = check(page, full, "local")

# Entity pages: /infrastructure/, /chains/{id}/, /faq/ (tools/pages.py)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import pages
files, qa, _ = pages.build(v["html"], R, I, built)
for rel, text in files.items():
    os.makedirs(os.path.dirname(rel) or ".", exist_ok=True)
    open(rel, "w").write(text)
def exists(p):
    p = p.lstrip("/")
    return os.path.isfile(p + "index.html" if p.endswith("/") or not p else p)
probs = pages.check(files, R, I, qa, exists)
home_links = sorted(set(re.findall(r'href="(/chains/[^"]+/)"', page)))
if len(home_links) != len(R["chains"]): probs.append(f"home links to {len(home_links)} chain pages, expected {len(R['chains'])}")
print(f"pages: {len(files)} files, " + ("all checks pass" if not probs else "FAILED:\n  " + "\n  ".join(probs)))
ok = ok and not probs
if len(sys.argv) > 2 and sys.argv[1] == "--check":
    import urllib.request
    get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "prerender-check"})).read().decode()
    ok = check(get(sys.argv[2]), get(sys.argv[2].rstrip("/") + "/index.md"), sys.argv[2]) and ok
sys.exit(0 if ok else 1)
