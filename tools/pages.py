"""Static entity pages, called by prerender.py after it has the Chrome snapshot of the home page.

Writes /infrastructure/, /chains/{id}/ (plus /chains/{id}.md) and /faq/. Every fact comes from
data.js (R) and infra.js (I). Pages are plain HTML: no app.js, root-absolute asset paths.

URL form: directories end in a slash (/chains/bitcoin/). url() is the only place that builds them.
"""
import html as H, json, re
from html.parser import HTMLParser
from datetime import date

SITE = "https://pqailivestatus.com"
LABEL = {"live": "Signing live", "in_progress": "In progress", "planned": "Planned", "research": "Research",
         "no_public_plan": "No plan found", "not_established": "Not established"}
# Plain words for each chain status, taken from statusRules in data.js
STATUS_WORDS = {"live": "users can already sign with post-quantum signatures on mainnet",
                "in_progress": "post-quantum work is on a test network or partly live",
                "planned": "a post-quantum plan has been announced",
                "research": "the post-quantum approach is still undecided",
                "not_established": "its post-quantum status is unconfirmed"}
# The data has no category field. These six are the trading venues named in the FAQ. Kept in one place.
EXCHANGES = ["coinbase", "binance", "kraken", "okx", "bybit", "upbit"]
RELATIVE = re.compile(r"\b(within|in months|in weeks|in days|soon|next week|next month)\b", re.I)


def url(path=""):
    """Canonical absolute URL. path is '' for home, 'chains/x' or 'faq' for directories."""
    return SITE + "/" + (path.strip("/") + "/" if path.strip("/") else "")


def href(path=""):
    return url(path)[len(SITE):]


e = lambda s: H.escape(str(s), quote=True)


def long_day(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"


def when_phrase(label):
    """'By Q1/Q2 2027' -> 'by Q1/Q2 2027', 'End of 2027' -> 'by the end of 2027', 'December 2029' -> 'in December 2029'."""
    if label.startswith("By "): return "by " + label[3:]
    if label.startswith("End of "): return "by the end of " + label[7:]
    if label.startswith("No later than"): return "no later than" + label[len("No later than"):]
    return "in " + label


def inl(label):
    """A date label inside a sentence: 'By Q1/Q2 2027' -> 'by Q1/Q2 2027', 'Q1 2027 (L1 target)' -> 'Q1 2027, L1 target'."""
    if re.match(r"(By|End of|No later than) ", label): label = label[0].lower() + label[1:]
    return re.sub(r"\s*\(([^()]*)\)$", r", \1", label)


def answer(c):
    """First sentence on a chain page. Uses the data's own terms: fully post-quantum or not, the target, the status."""
    if c["fullKind"] == "live":
        lead = f"Yes. {c['name']} is fully post-quantum"
    elif c["fullKind"] == "target":
        lead = f"Not fully yet. {c['name']} is targeted to be fully post-quantum {when_phrase(c['fullLabel'])}"
    else:
        lead = f"Not yet. {c['name']} has not published a date for being fully post-quantum"
    words = STATUS_WORDS.get(c['status'], LABEL.get(c['status'], c['status']).lower())
    return f"{lead}. {words[0].upper() + words[1:]}."


def chain_title(c):
    n = c["name"]
    if c["fullKind"] == "target":
        lab = c["fullLabel"]
        if re.match(r"(By|End of|No later than) ", lab): lab = lab[0].lower() + lab[1:]
        short = re.sub(r"\s*\(L1 target\)", " (L1)", lab)
        cands = [f"Is {n} quantum safe? Post-quantum target: {short}", f"Is {n} quantum safe? Target: {short}",
                 f"Is {n} quantum safe? Target: {re.sub(r' *[(].*[)]', '', lab)}"]
    elif c["fullKind"] == "live":
        cands = [f"Is {n} quantum safe? Fully post-quantum"]
    else:
        cands = [f"Is {n} quantum safe? Post-quantum signing live, no full date" if c["status"] == "live" else "",
                 f"Is {n} quantum safe? Signing live, no full date yet" if c["status"] == "live" else "",
                 f"Is {n} quantum safe? No post-quantum date yet"]
    cands.append(f"Is {n} quantum safe?")
    return next(t for t in cands if t and len(t) <= 60)


def clip(s, n=160):
    if len(s) <= n: return s
    cut = s[:n]
    return cut[:cut.rfind(". ") + 1] if ". " in cut else cut.rsplit(" ", 1)[0] + "."


def chain_desc(c, checked):
    """The answer without its 'Not yet.' lead, with the ticker after the name, plus the checked date if it fits."""
    tick = f" ({c['ticker']})" if c.get("ticker") and c["ticker"] != c["name"] else ""
    body = re.sub(r"^(Not fully yet|Not yet|Yes)\. ", "", answer(c)).replace(c["name"], c["name"] + tick, 1)
    for s in (body + f" Timeline and sources, checked {long_day(checked)}.", body + f" Checked {long_day(checked)}.", body):
        if len(s) <= 160: return s
    return clip(body)


def order_key(c):
    k = {"live": 0, "target": 1, "none": 2}[c["fullKind"]]
    return (k, c["fullDate"] or "9999", c["name"])


def head(title, desc, path, ld, extra=""):
    u = url(path)
    ldj = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{u}">
<meta property="og:url" content="{u}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Post-Quantum Readiness Tracker">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:creator" content="@adiihq">
<meta name="twitter:image" content="{SITE}/assets/share.png">
{extra}<link rel="icon" type="image/png" href="/assets/computer.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/Newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<script defer src="/_vercel/insights/script.js"></script>
<script type="application/ld+json">{ldj}</script>
</head>
<body class="page">
<div class="shell" id="top">
  <main>
"""


def foot(note, checked):
    return f"""    <footer class="notes">
      {note}
      <p class="checked">Checked {long_day(checked)}</p>
    </footer>
  </main>
</div>
</body></html>
"""


def graph(path, title, desc, built, crumbs, extra=()):
    u = url(path)
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Post-quantum readiness tracker"},
        {"@type": "Person", "@id": SITE + "/#adithya", "name": "Adithya", "url": "https://x.com/adiihq", "sameAs": ["https://x.com/adiihq"]},
        {"@type": "WebPage", "@id": u + "#page", "url": u, "name": title, "description": desc, "inLanguage": "en",
         "isPartOf": {"@id": SITE + "/#site"}, "author": {"@id": SITE + "/#adithya"}, "dateModified": built,
         "breadcrumb": {"@id": u + "#crumbs"}},
        {"@type": "BreadcrumbList", "@id": u + "#crumbs", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(crumbs)]},
        *extra]}


def crumbs_html(crumbs):
    parts = [f'<a href="{href(p)}">{e(n)}</a>' for n, p in crumbs[:-1]] + [f'<span aria-current="page">{e(crumbs[-1][0])}</span>']
    return '<nav class="crumbs mono" aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>\n"


def links_html(c):
    return "<ul class=\"srcs\">" + "".join(f'<li><a href="{e(l["url"])}" rel="noopener">{e(l["title"])}</a></li>' for l in c["links"]) + "</ul>"


def chain_link(c):
    return f'<a href="{href("chains/" + c["id"])}">{e(c["name"])}</a>'


def build(snapshot, R, I, built):
    """Return {relative file path: text}."""
    chains = sorted(R["chains"], key=order_key)
    rc, ic = R["checked"], I["checked"]
    note = re.search(r'<div class="note">.*?</p></div>', snapshot, re.S).group(0)
    chead = re.search(r'<div id="chains".*?(<div class="row-grid head">.*?)<div class="rows">', snapshot, re.S).group(1)
    out = {}
    home = ("Tracker", "")

    # /infrastructure/
    i0 = snapshot.find('<div id="infrastructure"'); i1 = snapshot.find('<footer class="notes">')
    panel = snapshot[i0:i1].rstrip()
    panel = panel.replace(' role="tabpanel" aria-labelledby="tab-infrastructure"', "").replace(' hidden=""', "")
    panel = panel.replace('src="assets/', 'src="/assets/')
    title = "Post-Quantum Readiness of Exchanges, Wallets and Big Tech"
    names = [c["name"] for c in I["items"]]
    desc = clip(f"When Coinbase, Binance, Kraken, Cloudflare, Apple and {len(names) - 5} more companies go post-quantum: what is live today, the official dates, and a source for every row.")
    crumbs = [home, ("Infrastructure", "infrastructure")]
    live = [c for c in I["items"] if c["status"] == "live"]
    out["infrastructure/index.html"] = head(title, desc, "infrastructure", graph("infrastructure", title, desc, built, crumbs)) + crumbs_html(crumbs) + f"""    <section class="hero">
      <h1>When does infrastructure go post-quantum?</h1>
      <p>{len(names)} exchanges, custodians, wallets, banks and tech companies: what each has live today against quantum attacks, and the date it has set for the rest. {len(live)} have post-quantum protection live for customers now.</p>
      <p class="by">A personal project by <a href="https://x.com/adiihq">Adithya</a>. For blockchains, see <a href="/">the chain tracker</a> or the <a href="{href('faq')}">FAQ</a>.</p>
    </section>
    <section class="list" aria-label="Infrastructure">
      {panel}
    </section>
""" + foot(note, ic)

    # /chains/{id}/
    by_kind = {}
    for c in chains: by_kind.setdefault(c["fullKind"], []).append(c)
    live_sign = [c for c in chains if c["status"] == "live"]
    for idx, c in enumerate(chains):
        p = "chains/" + c["id"]
        title, desc = chain_title(c), chain_desc(c, rc)
        q = f"Is {c['name']} quantum safe?"
        crumbs = [home, (c["name"], p)]
        row = re.search(r'<details class="chain" id="%s">(<summary class="row-grid">.*?</summary>)' % re.escape(c["id"]), snapshot, re.S).group(1)
        row = row.replace('<summary class="row-grid">', '<div class="row-grid">').replace("</summary>", "</div>").replace('src="assets/', 'src="/assets/')
        group = by_kind[c["fullKind"]]
        me = lambda x: f"<strong>{e(x['name'])}</strong>" if x is c else chain_link(x)   # no link to the page itself
        if c["fullKind"] == "target":
            pos = group.index(c) + 1
            cmp = (f"{c['name']} is one of {len(group)} chains in this tracker with a published date for being fully post-quantum. "
                   f"By that date it is number {pos} of {len(group)}, in this order: " +
                   ", ".join(f"{me(x)} ({e(inl(x['fullLabel']))})" for x in group) + ".")
        elif c["fullKind"] == "none":
            cmp = (f"{c['name']} is one of {len(group)} chains in this tracker with no published date for being fully post-quantum: " +
                   ", ".join(me(x) for x in group) + ".")
        else:
            cmp = f"{c['name']} is one of {len(group)} fully post-quantum chains in this tracker."
        if live_sign:
            cmp += (" Chains where users can already sign with post-quantum signatures on mainnet: " +
                    ", ".join(me(x) for x in live_sign) + ".")
        nb = [chains[j] for j in (idx - 1, idx + 1, idx + 2) if 0 <= j < len(chains) and j != idx][:3]
        facts = [("Status", f'<span class="st {e(c["status"])}">{e(LABEL[c["status"]])}</span>'),
                 ("Fully post-quantum", e(c["fullLabel"])),
                 ("In short", e(c["headline"]))]
        if c.get("milestone"): facts.insert(2, ("Earlier step", f'{e(c["milestone"]["label"])} ({e(long_day(c["milestone"]["date"]))})'))
        if c.get("scheme"): facts.append(("Scheme", f'<span class="tag mono {e(c["scheme"]["type"])}">{e(c["scheme"]["label"])}</span>'))
        if c.get("ticker"): facts.append(("Ticker", e(c["ticker"])))
        ms = f' An earlier step: {e(c["milestone"]["label"])}, by {e(long_day(c["milestone"]["date"]))}.' if c.get("milestone") else ""
        md_link = f'<link rel="alternate" type="text/markdown" href="/{p}.md" title="Markdown version for agents">\n'
        ld = graph(p, title, desc, built, crumbs, extra=[{"@type": "Thing", "@id": url(p) + "#chain", "name": c["name"]}])
        ld["@graph"][2]["about"] = {"@id": url(p) + "#chain"}
        out[p + "/index.html"] = head(title, desc, p, ld, md_link) + crumbs_html(crumbs) + f"""    <section class="hero">
      <img class="logo big" src="/assets/logos/{e(c['id'])}.png" alt="" width="48" height="48">
      <h1>{e(q)}</h1>
      <p class="answer">{e(answer(c))}</p>
      <p class="by">From a post-quantum readiness tracker of {len(chains)} blockchains, a personal project by <a href="https://x.com/adiihq">Adithya</a>. Checked {long_day(rc)}.</p>
    </section>
    <dl class="facts">{"".join(f'<div><dt class="mono sub">{k}</dt><dd>{v}</dd></div>' for k, v in facts)}</dl>
    <section class="block">
      <h2 class="mono sub">Timeline to 2030</h2>
      <div class="box">{chead}<div class="chain static">{row}</div></div>
    </section>
    <section class="block">
      <h2 class="mono sub">What is live now</h2>
      <p>{e(c['now'])}</p>
    </section>
    <section class="block">
      <h2 class="mono sub">When {e(c['name'])} is fully post-quantum</h2>
      <p>{e(c['missing'])}{ms}</p>
    </section>
    <section class="block">
      <h2 class="mono sub">{"Sources" if len(c["links"]) > 1 else "Source"}</h2>
      {links_html(c)}
    </section>
    <section class="block">
      <h2 class="mono sub">Compared with other chains</h2>
      <p>{cmp}</p>
    </section>
    <nav class="block next" aria-label="More chains">
      <h2 class="mono sub">More chains</h2>
      <ul>{"".join(f'<li><a href="{href("chains/" + x["id"])}">Is {e(x["name"])} quantum safe?</a></li>' for x in nb)}<li><a href="/">All {len(chains)} chains on one timeline</a></li><li><a href="{href('faq')}">Post-quantum crypto FAQ</a></li></ul>
    </nav>
""" + foot(note, rc)
        out[p + ".md"] = "\n".join([
            f"# {q}", "", answer(c), "",
            f"- Status: {LABEL[c['status']]} ({R['statusRules'].get(c['status'], '')})",
            f"- Fully post-quantum: {c['fullLabel']}",
            *([f"- Earlier step: {c['milestone']['label']} ({long_day(c['milestone']['date'])})"] if c.get("milestone") else []),
            f"- In short: {c['headline']}",
            f"- Checked: {rc}", "", "## What is live now", "", c["now"], "",
            f"## When {c['name']} is fully post-quantum", "", c["missing"], "", "## Sources", "",
            *[f"- [{l['title']}]({l['url']})" for l in c["links"]], "",
            f"Page: {url(p)}", f"From the post-quantum readiness tracker at {SITE}/, a personal project by Adithya (https://x.com/adiihq).", ""])

    # /faq/
    full = [c for c in chains if c["fullKind"] == "live"]
    dated, undated = by_kind.get("target", []), by_kind.get("none", [])
    ilive = [c for c in I["items"] if c["status"] == "live"]
    byi = {c["id"]: c for c in I["items"]}
    ex = [byi[i] for i in EXCHANGES if i in byi]
    infra_link = lambda c: f'<a href="{href("infrastructure")}#infra-{e(c["id"])}">{e(c["name"])}</a>'
    green_rule = "live now, or officially targeted by the end of March 2027"
    first = [c for c in dated if c["fullDate"] == dated[0]["fullDate"]] if dated else []
    btc, eth = next((c for c in chains if c["id"] == "bitcoin"), None), next((c for c in chains if c["id"] == "ethereum"), None)
    qa = [
        ("Which blockchains are post-quantum secure today?",
         (f"{len(full)} of the {len(chains)} chains tracked here are fully post-quantum. " if full else f"None of the {len(chains)} chains tracked here is fully post-quantum yet. ")
         + (f"On {' and '.join(chain_link(c) for c in live_sign)}, users can already sign with post-quantum signatures on mainnet." if live_sign else "")),
        ("Which chains have post-quantum signing live?",
         f"{' and '.join(chain_link(c) for c in live_sign)}. \"Signing live\" covers user signatures only, not the whole chain."),
        ("Which blockchains will be quantum resistant first?",
         "By published target date, the first to be fully post-quantum are " + " and ".join(f"{chain_link(c)} ({e(inl(c['fullLabel']))})" for c in first) + "." if first else "No chain has a published date."),
        ("Which chains have a date for being fully post-quantum?",
         "In date order: " + ", ".join(f"{chain_link(c)} ({e(inl(c['fullLabel']))})" for c in dated) + "."),
        ("Which chains have no date for being fully post-quantum?",
         ", ".join(chain_link(c) for c in undated) + ". Each chain page says what that chain has published so far."),
    ]
    if btc: qa.append(("When will Bitcoin be quantum resistant?",
         f"{e(answer(btc))} {e(btc['now'])} The next step in the data: {e(btc['headline'])}. More on the {chain_link(btc)} page."))
    if eth: qa.append(("Is Ethereum quantum safe?",
         f"{e(answer(eth))} {e(eth['missing'])}" + (f" An earlier step: {e(eth['milestone']['label'])}, by {e(long_day(eth['milestone']['date']))}." if eth.get("milestone") else "") + f" More on the {chain_link(eth)} page."))
    qa += [
        ("What are Coinbase, Binance, Kraken, OKX, Bybit and Upbit doing about post-quantum?",
         " ".join(f"{infra_link(c)}: {e(c['headline'])}{'' if c['headline'].endswith('.') else '.'}" for c in ex) + f" None of them has a published date. See <a href=\"{href('infrastructure')}\">all {len(I['items'])} companies</a>."),
        ("Which companies already have post-quantum protection live?",
         ", ".join(infra_link(c) for c in ilive) + f". Each row on the <a href=\"{href('infrastructure')}\">infrastructure page</a> says what is covered."),
        ("What does \"Signing live\" mean?",
         f"Users can sign on mainnet with post-quantum signatures. It covers user signatures only. A chain can have signing live and still have no date for being fully post-quantum."),
        ("What do the green and red dates mean?",
         f"A green date means {green_rule}. A red date means later than March 2027, or no date. The same rule is used for every row."),
        ("Who makes this tracker, and how is it checked?",
         f"It is a personal project by <a href=\"https://x.com/adiihq\">Adithya</a>. Every row links to its sources, and the data was last checked on {long_day(max(rc, ic))}. If something is wrong, a DM on X gets it fixed."),
    ]
    title = "Post-Quantum Crypto FAQ: Which Chains Are Ready?"
    desc = clip(f"Which blockchains are post-quantum secure, which have signing live, and when Bitcoin and Ethereum get there. Answers from a tracker of {len(chains)} chains and {len(I['items'])} companies.")
    crumbs = [home, ("FAQ", "faq")]
    plain = lambda s: H.unescape(re.sub(r"<[^>]+>", "", s))
    faq_ld = {"@type": "FAQPage", "@id": url("faq") + "#faq", "mainEntity": [
        {"@type": "Question", "name": q_, "acceptedAnswer": {"@type": "Answer", "text": plain(a_)}} for q_, a_ in qa]}
    out["faq/index.html"] = head(title, desc, "faq", graph("faq", title, desc, built, crumbs, extra=[faq_ld])) + crumbs_html(crumbs) + f"""    <section class="hero">
      <h1>Post-quantum crypto FAQ</h1>
      <p>Short answers about when blockchains and the companies around them go post-quantum. Every answer comes from the tracker's data, checked {long_day(max(rc, ic))}.</p>
    </section>
    <section class="faq">
""" + "".join(f'      <div class="qa"><h2>{e(q_)}</h2><p>{a_}</p></div>\n' for q_, a_ in qa) + """    </section>
""" + foot(note, max(rc, ic))
    return out, qa, chains


class Meta(HTMLParser):
    def __init__(self):
        super().__init__(); self.title = None; self.desc = None; self.canon = None; self.hrefs = []; self._t = False; self.ld = []; self._ld = False
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "title": self._t = True; self.title = ""
        if tag == "meta" and a.get("name") == "description": self.desc = a.get("content")
        if tag == "link" and a.get("rel") == "canonical": self.canon = a.get("href")
        if tag == "a" and a.get("href"): self.hrefs.append(a["href"])
        if tag == "script" and a.get("type") == "application/ld+json": self._ld = True; self.ld.append("")
    def handle_endtag(self, tag):
        if tag == "title": self._t = False
        if tag == "script": self._ld = False
    def handle_data(self, d):
        if self._t: self.title += d
        if self._ld: self.ld[-1] += d


def visible(page):
    return H.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", "", page, flags=re.S)))


def check(files, R, I, qa, exists):
    """files: {path: text}. exists(path) -> bool for root-relative hrefs. Returns a list of problems."""
    bad = []
    for path, text in files.items():
        if "\u2014" in text or "\u2013" in text: bad.append(f"{path}: dash")
        if path.endswith(".md"):
            if RELATIVE.search("\n".join(text.splitlines()[:3])): bad.append(f"{path}: relative time in first lines")
            continue
        m = Meta(); m.feed(text)
        want = url(path[:-len("index.html")].rstrip("/"))
        if m.canon != want: bad.append(f"{path}: canonical {m.canon} != {want}")
        if not m.title or len(m.title) > 60: bad.append(f"{path}: title length {len(m.title or '')}")
        if not m.desc or len(m.desc) > 160: bad.append(f"{path}: description length {len(m.desc or '')}")
        for s, what in [(m.title, "title"), (m.desc, "description")]:
            if s and RELATIVE.search(s): bad.append(f"{path}: relative time in {what}")
        try: [json.loads(x) for x in m.ld]
        except Exception as x: bad.append(f"{path}: JSON-LD {x}")
        if not m.ld: bad.append(f"{path}: no JSON-LD")
        t = visible(text)
        for w in [r"\bNone\b(?! of)", r"\bnull\b", r"\bundefined\b", r"\(\)", r"\bNaN\b"]:
            if re.search(w, t): bad.append(f"{path}: {w} in text")
        for leak in [r"\*\*\w", r"\]\(http", r"^\s*#+ ", r"\| ---"]:
            if re.search(leak, t, re.M): bad.append(f"{path}: leaked markdown {leak}")
        if "needs JavaScript" in t: bad.append(f"{path}: noscript claim")
        if "StarkWare" in t.replace("starkware.co", ""): bad.append(f"{path}: StarkWare in visible text")
        for h_ in m.hrefs:
            if h_.startswith("/"):
                pth = h_.split("#")[0]
                if not exists(pth): bad.append(f"{path}: broken link {h_}")
                if re.fullmatch(r"/(chains/[^/.]+|infrastructure|faq)", pth): bad.append(f"{path}: link without slash {h_}")
        ans = re.search(r'<p class="answer">(.*?)</p>', text, re.S)
        if ans and RELATIVE.search(ans.group(1)): bad.append(f"{path}: relative time in first sentence")
    for c in R["chains"]:
        p = f"chains/{c['id']}/index.html"
        if p not in files: bad.append("missing page " + p); continue
        t = visible(files[p])
        if c["name"] not in t: bad.append(f"{p}: name missing")
        for l in c["links"]:
            if l["url"] not in files[p] and H.escape(l["url"]) not in files[p]: bad.append(f"{p}: source missing {l['url']}")
    inf = files.get("infrastructure/index.html", "")
    for c in I["items"]:
        if c["name"] not in visible(inf): bad.append(f"infrastructure: missing {c['name']}")
        if not any(l["url"] in inf or H.escape(l["url"]) in inf for l in c["links"]): bad.append(f"infrastructure: no source for {c['name']}")
    faq = files.get("faq/index.html", "")
    m = Meta(); m.feed(faq)
    ld = next((g for x in m.ld for g in json.loads(x)["@graph"] if g.get("@type") == "FAQPage"), None)
    vis = [H.unescape(re.sub(r"<[^>]+>", "", a)) for _, a in qa]
    if not ld or [q["acceptedAnswer"]["text"] for q in ld["mainEntity"]] != vis: bad.append("faq: FAQPage text differs from visible answers")
    for q_, a_ in qa:
        if RELATIVE.search(q_ + " " + a_): bad.append(f"faq: relative time in '{q_}'")
    return bad
