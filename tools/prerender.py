#!/usr/bin/env python3
"""Write the agent-readable copies of the site. Run from site/: python3 tools/prerender.py

The page is drawn by app.js. This opens it in Chrome, saves the drawn HTML back into
index.html (so readers that never run JavaScript see every row), and writes index.md,
llms.txt, llms-full.txt and data.json from the same data. app.js redraws the rows on load,
so running this again on its own output is safe.
"""
import json, os, re, subprocess, sys, time, socket, html as H
from datetime import date

SITE = "https://postaistatus.com"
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

sys.path.insert(0, os.path.join(ROOT, "tools"))
import pages, og, changes as changelog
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
    pages.WEBSITE,
    {"@type": "Person", "@id": SITE + "/#adithya", "name": "Adithya", "url": "https://x.com/adiihq", "sameAs": ["https://x.com/adiihq"]},
    {"@type": "Dataset", "@id": SITE + "/#dataset", "url": SITE + "/",
     "name": "Post-quantum readiness of blockchains and crypto infrastructure",
     "description": f"When each of {len(R['chains'])} blockchains and {len(I['items'])} infrastructure companies (exchanges, custodians, wallets, banks, big tech) goes post-quantum: what is live, the official target dates, and sources for each.",
     "keywords": ["post-quantum", "quantum readiness", "quantum resistant blockchain", "post-quantum cryptography", "Bitcoin quantum", "Ethereum quantum", "crypto exchanges post-quantum"],
     "creator": {"@id": SITE + "/#adithya"}, "dateModified": checked, "isAccessibleForFree": True,
     "license": "https://creativecommons.org/licenses/by/4.0/",
     "isBasedOn": ["https://x.com/0xstark/status/2128858614626766960", "https://x.com/binji_x/status/2128872332823257295"],
     "distribution": [
       {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": SITE + "/data.json"},
       {"@type": "DataDownload", "encodingFormat": "text/markdown", "contentUrl": SITE + "/index.md"}]},
    {"@type": "ItemList", "name": "Blockchains, in the order shown", "numberOfItems": len(R["chains"]),
     "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c["name"], "url": f"{SITE}/chains/{c['id']}/"}
                         for i, c in enumerate(chains_shown)]},
    {"@type": "ItemList", "name": "Infrastructure companies, in the order shown", "numberOfItems": len(infra_shown),
     "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c["name"],
                          "url": SITE + "/" + ("companies/no-public-plan/#" + c["id"] if c["status"] == "no_public_plan" else f"companies/{c['id']}/")}
                         for i, c in enumerate(infra_shown)]},
  ]}
page = re.sub(r'\n?<script type="application/ld\+json">.*?</script>', "", v["html"], flags=re.S)
page = page.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>\n</head>", 1)
page = re.sub(r"\s*</body>\s*</html>\s*$", "\n</body></html>\n", page)   # the browser adds a newline each run
open("index.html", "w").write(page)

intro = f"""# postAIstatus.com: post-quantum readiness tracker

When each blockchain and each piece of crypto infrastructure goes post-quantum: what is live, the official target dates, and a source for every row.

- Website: {SITE}/
- Data as JSON: {SITE}/data.json
- Checked: {checked}
- A personal project by Adithya (https://x.com/adiihq). Corrections: DM on X.
- Colours on the site: green means live now or officially targeted by the end of March 2027, red means later or no date.

## Key facts

""" + "".join(f"- {f}\n" for f in pages.key_facts(R, I))
full = intro + "\n" + v["chains"].replace("# ", "## ", 1) + "\n\n" + v["infra"].replace("# ", "## ", 1) + "\n"
open("index.md", "w").write(full)
open("llms-full.txt", "w").write(full)
llms = (f"""# postAIstatus.com: post-quantum readiness tracker

> When {len(R['chains'])} blockchains and {len(I['items'])} infrastructure companies go post-quantum: what is live, the official target dates, and sources. Checked {checked}. A personal project by Adithya (https://x.com/adiihq).

Every row has a status, a date and at least one source link. Dates are the ones each project or company has published; no date means none was found.

## Data
- [Everything as Markdown]({SITE}/index.md): both lists in full, with sources
- [Everything as JSON]({SITE}/data.json): the raw data behind the page
- [Full text for LLMs]({SITE}/llms-full.txt): same as index.md

## Pages
- [Chains, all on one timeline]({SITE}/): {", ".join(c["name"] for c in chains_shown)}
- [Infrastructure]({SITE}/infrastructure/): {", ".join(c["name"] for c in infra_shown)}
- [FAQ]({SITE}/faq/): short answers generated from the data
- [Comparisons]({SITE}/compare/): Bitcoin, Ethereum and Solana, two at a time

## Key facts
""" + "".join(f"- {f}\n" for f in pages.key_facts(R, I)))
json.dump({"site": SITE + "/", "checked": checked, "author": {"name": "Adithya", "url": "https://x.com/adiihq"},
           "license": "CC BY 4.0", "chains": R, "infrastructure": I}, open("data.json", "w"), ensure_ascii=False, indent=1)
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

# Entity pages (tools/pages.py): /infrastructure/, /faq/, /chains/{id}/, /companies/..., /compare/...
log = changelog.changes()
site = pages.build(v["html"], R, I, changes=log)
files = site["files"]
for d in ("chains", "companies", "compare"):   # drop pages for rows that no longer have one
    for base, _, names in os.walk(d):
        for n in names:
            rel = os.path.join(base, n)
            if rel not in files: os.remove(rel); print("removed", rel)
for rel, text in files.items():
    os.makedirs(os.path.dirname(rel) or ".", exist_ok=True)
    open(rel, "w").write(text)
drawn = og.render(site["og"])
print(f"og: {len(site['og'])} images, {drawn} redrawn")

paged = site["paged"]
open("llms.txt", "w").write(llms + f"""
## Companies
- [Crypto exchanges]({SITE}/companies/exchanges/): {", ".join(c["name"] for c in site["members"]["exchange"])}
- [Crypto custodians]({SITE}/companies/custodians/): {", ".join(c["name"] for c in site["members"]["custodian"])}
- [Crypto wallets]({SITE}/companies/wallets/): {", ".join(c["name"] for c in site["members"]["wallet"])}
- [No public post-quantum plan]({SITE}/companies/no-public-plan/): {", ".join(c["name"] for c in site["noplan"])}

## Method
- [How each row is decided]({SITE}/method/): what the statuses and the green and red dates mean, what counts as a source, how to send a correction

## Changes
""" + "".join(f"- {x['date']}: {x['text']}\n" for x in log) + """
## Comparisons
""" + "".join(f"- [{n}]({SITE}/compare/{a}-vs-{b}/) ([Markdown]({SITE}/compare/{a}-vs-{b}.md))\n"
              for a, b in pages.PAIRS for n in [f"{byid[a]['name']} vs {byid[b]['name']}"]) + """
## One page per chain
""" + "".join(f"- [Is {c['name']} quantum safe?]({SITE}/chains/{c['id']}/) ([Markdown]({SITE}/chains/{c['id']}.md))\n" for c in chains_shown) + """
## One page per company with a public plan
""" + "".join(f"- [{pages.co_question(c)}]({SITE}/companies/{c['id']}/) ([Markdown]({SITE}/companies/{c['id']}.md))\n" for c in paged))

# lastmod is the checked date of the data a page shows (see tools/pages.py), never the build time
lastmod = dict(site["pages"])
order = ["", "infrastructure", "faq", "compare", "method"]
urls = [("", checked)] + \
       [(p, lastmod[p]) for p in order[1:]] + sorted((p, m) for p, m in lastmod.items() if p not in order)
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}/{p}{'/' if p and '.' not in p else ''}</loc><lastmod>{m}</lastmod></url>\n" for p, m in urls) + "</urlset>\n")

def exists(p):
    p = p.lstrip("/")
    return os.path.isfile(p + "index.html" if p.endswith("/") or not p else p)
probs = pages.check(site, R, I, exists, og.size)
probs += pages.check_page("index.html", page, exists)
# the home rows link to every chain page, every company page and the no-plan page
links = set(re.findall(r'href="(/(?:chains|companies)/[^"]+)"', page))
want = {f"/chains/{c['id']}/" for c in R["chains"]} | {pages.co_href(c) for c in I["items"]}
if want - links: probs.append(f"home has no link to {sorted(want - links)[:5]}")
# Key facts: the page (app.js) and pages.key_facts() must say the same thing, word for word
shown = [H.unescape(re.sub(r"<[^>]+>", "", x)) for x in re.findall(r"<li>(.*?)</li>", re.search(r'<section class="keyfacts".*?</section>', page, re.S).group(0), re.S)]
if shown != pages.key_facts(R, I): probs.append(f"key facts differ: page {shown} vs data {pages.key_facts(R, I)}")
if 'href="/method/"' not in page: probs.append("home footer has no link to /method/")
if "post-quantum readiness tracker" not in re.search(r'<section class="hero">.*?</section>', page, re.S).group(0): probs.append("hero lacks the category phrase")
sm = open("sitemap.xml").read()
for loc in re.findall(r"<loc>([^<]+)</loc>", sm):
    if not loc.endswith("/"): probs.append(f"sitemap has a non-HTML URL {loc}")
    elif not exists(loc[len(SITE):]): probs.append(f"sitemap URL has no page {loc}")
for p, m in site["pages"]:
    if f"<loc>{pages.url(p)}</loc><lastmod>{m}</lastmod>" not in sm: probs.append(f"sitemap lastmod for /{p} is not {m}")
rb = open("robots.txt").read()
for bot in "OAI-SearchBot ChatGPT-User GPTBot PerplexityBot Perplexity-User ClaudeBot Claude-SearchBot Claude-User Google-Extended Applebot-Extended Bingbot CCBot".split():
    if f"User-agent: {bot}\n" not in rb: probs.append(f"robots.txt does not name {bot}")
if re.search(r"^Disallow:\s*/", rb, re.M): probs.append("robots.txt disallows something")
for f in ("favicon.ico", "assets/icon-32.png", "assets/icon-192.png", "site.webmanifest"):
    if not os.path.isfile(f): probs.append("missing " + f)
print(f"pages: {len(files)} files, " + ("all checks pass" if not probs else "FAILED:\n  " + "\n  ".join(probs)))
ok = ok and not probs

# --check URL: the same checks on a live host. Canonicals must name postaistatus.com whichever host serves them.
if len(sys.argv) > 2 and sys.argv[1] == "--check":
    import urllib.request, urllib.error
    base = sys.argv[2].rstrip("/")
    def get(u):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "prerender-check"})).read().decode()
        except urllib.error.HTTPError as x: return x.code
    home = get(base + "/")
    ok = check(home, get(base + "/index.md"), base) and ok if isinstance(home, str) else False
    sample = ["chains/bitcoin", "companies/coinbase", "companies/cloudflare", "companies/exchanges", "companies/no-public-plan",
              "compare/bitcoin-vs-ethereum", "compare", "infrastructure", "faq", "method"]
    for p in sample:
        t = get(f"{base}/{p}/")
        if not isinstance(t, str): print(f"  {base}/{p}/: HTTP {t} (not deployed yet?)"); ok = False; continue
        bad = pages.check_page(p + "/index.html", t)
        print(f"  {base}/{p}/: " + ("ok" if not bad else "FAILED: " + "; ".join(bad))); ok = ok and not bad
    for p in ["chains/bitcoin.md", "companies/coinbase.md", "robots.txt", "favicon.ico", "site.webmanifest", "assets/og/home.png"]:
        try: urllib.request.urlopen(urllib.request.Request(f"{base}/{p}", headers={"User-Agent": "prerender-check"})); print(f"  {base}/{p}: ok")
        except urllib.error.HTTPError as x: print(f"  {base}/{p}: HTTP {x.code}"); ok = False
    try:
        urllib.request.urlopen(urllib.request.Request(f"{base}/no-such-page/", headers={"User-Agent": "prerender-check"}))
        print(f"  {base}/no-such-page/: 200, expected 404"); ok = False
    except urllib.error.HTTPError as x:
        body = x.read().decode(errors="replace")
        good = x.code == 404 and "Page not found" in body
        print(f"  {base}/no-such-page/: HTTP {x.code}" + (", custom page ok" if good else ", not the custom 404 page")); ok = ok and good
sys.exit(0 if ok else 1)
