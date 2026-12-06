"""Static entity pages, called by prerender.py after it has the Chrome snapshot of the home page.

Writes /infrastructure/, /faq/, /chains/{id}/, /companies/{id}/, /companies/no-public-plan/,
/companies/{exchanges,custodians,wallets}/, /compare/ and /compare/{a}-vs-{b}/, plus a .md copy of every
page under /chains/, /companies/ and /compare/{pair}/. Every fact comes from data.js (R) and infra.js (I),
including the `category` field in infra.js. Pages are plain HTML: no app.js, root-absolute asset paths.

URL form: directories end in a slash (/chains/bitcoin/). url() is the only place that builds them.
Dates: each page's dateModified, visible "Last updated" and sitemap lastmod are the checked date of the
data the page shows, not the build date, so they only move when the facts were checked again.
"""
import html as H, json, os, re
from html.parser import HTMLParser
from datetime import date

SITE = "https://postaistatus.com"
LABEL = {"live": "Signing live", "in_progress": "In progress", "planned": "Planned", "research": "Research",
         "no_public_plan": "No plan found", "not_established": "Not established"}
# Plain words for each chain status, taken from statusRules in data.js
STATUS_WORDS = {"live": "users can already sign with post-quantum signatures on mainnet",
                "in_progress": "post-quantum work is on a test network or partly live",
                "planned": "a post-quantum plan has been announced",
                "research": "the post-quantum approach is still undecided",
                "not_established": "its post-quantum status is unconfirmed"}
# Company statuses, the same words app.js shows under "How to read this" on the Infrastructure tab
CO_RULES = {"live": "customers can use it now", "in_progress": "beta, test network or partly live", "planned": "announced",
            "research": "being studied", "no_public_plan": "none on its site or X"}
CO_RANK = {"live": 0, "in_progress": 1, "planned": 2, "research": 3, "no_public_plan": 4}
# The `category` field in infra.js. Three have a hub page.
CATS = {"exchange": ("Exchange", "crypto exchanges"), "custodian": ("Custodian", "crypto custodians"),
        "wallet": ("Wallet", "crypto wallets"), "payments": ("Payments and stablecoins", "payments and stablecoin companies"),
        "cloud-web": ("Cloud and web", "cloud and web companies"), "big-tech": ("Big tech", "big tech companies"),
        "messaging": ("Messaging", "messaging apps"), "bank": ("Banking", "banking networks"),
        "infra": ("Crypto infrastructure", "crypto infrastructure companies"), "other": ("Security and other", "security and other companies")}
HUBS = {"exchange": {"path": "companies/exchanges", "crumb": "Exchanges", "lead": "Post-Quantum Crypto Exchanges",
                     "h1": "Which crypto exchanges are post-quantum ready?"},
        "custodian": {"path": "companies/custodians", "crumb": "Custodians", "lead": "Post-Quantum Crypto Custody",
                      "h1": "Which crypto custodians support post-quantum signing?"},
        "wallet": {"path": "companies/wallets", "crumb": "Wallets", "lead": "Post-Quantum Crypto Wallets",
                   "h1": "Which crypto wallets are post-quantum ready?"}}
NOPLAN = "companies/no-public-plan"
REPO = "https://github.com/RealAdii/pq-timeline"
# The domain each entity owns, for `sameAs` on its page. A source link counts as the entity's official site only
# when its host is this domain or a subdomain of it. Entities without one (only X posts, a forum, a GitHub repo,
# or another company's site, such as Ripple's for the XRP Ledger) get no sameAs. starkware.co is never used.
OFFICIAL = {
    "starknet": "starknet.io", "near": "near.org", "solana": "solana.com", "ethereum": "ethereum.org", "bnb": "bnbchain.org",
    "cardano": "cardano.org", "sui": "sui.io", "polygon": "polygon.technology", "tempo": "tempo.com", "stacks": "stacks.co",
    "celestia": "celestia.org", "bittensor": "bittensor.com", "zama": "zama.org",
    "cloudflare": "cloudflare.com", "aws": "aws.amazon.com", "google-cloud": "cloud.google.com", "azure": "microsoft.com",
    "akamai": "akamai.com", "fastly": "fastly.com", "apple": "apple.com", "firefox": "mozilla.org", "signal": "signal.org",
    "whatsapp": "whatsapp.com", "openssh": "openssh.com", "coinbase": "coinbase.com", "binance": "binance.com",
    "kraken": "kraken.com", "bybit": "bybit.com", "upbit": "upbit.com", "fireblocks": "fireblocks.com", "bitgo": "bitgo.com",
    "anchorage": "anchorage.com", "safe": "safe.global", "turnkey": "turnkey.com", "ledger": "ledger.com", "trezor": "trezor.io",
    "phantom": "phantom.com", "ready": "ready.co", "circle": "circle.com", "tether": "tether.io", "visa": "visa.com",
    "mastercard": "mastercard.com", "stripe": "stripe.com", "swift": "swift.com", "chainlink": "chain.link",
    "layerzero": "layerzero.network", "wormhole": "wormhole.com", "infura": "infura.io", "alchemy": "alchemy.com",
    "quicknode": "quicknode.com", "lido": "lido.fi", "eigenlayer": "eigenlayer.xyz", "lets-encrypt": "letsencrypt.org",
    "digicert": "digicert.com", "thales": "thalesgroup.com", "yubico": "yubico.com", "okta": "okta.com",
    "1password": "1password.com", "succinct": "succinct.xyz", "risc-zero": "risczero.com", "espresso": "espressosys.com"}
PRODUCTS = {"firefox", "openssh", "google-chrome-android"}   # software, not a company: typed Thing, not Organization
# Chain pairs the engines' fan-out searches run. No other pairs. The swapped order redirects (vercel.json).
PAIRS = [("bitcoin", "ethereum"), ("ethereum", "solana"), ("bitcoin", "solana")]
RELATIVE = re.compile(r"\b(within|in months|in weeks|in days|soon|today|tomorrow|yesterday|recently|currently|this (week|month|year)|"
                      r"next (week|month|year|couple|few)|last (week|month|year)|couple of (weeks|months)|upcoming|lately)\b", re.I)


def url(path=""):
    """Canonical absolute URL. path is '' for home, 'chains/x' or 'faq' for directories."""
    return SITE + "/" + (path.strip("/") + "/" if path.strip("/") else "")


def href(path=""):
    return url(path)[len(SITE):]


e = lambda s: H.escape(str(s), quote=True)


def long_day(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"


def andjoin(xs):
    xs = list(xs)
    return "".join(xs) if len(xs) < 2 else ", ".join(xs[:-1]) + " and " + xs[-1]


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


def host_of(u):
    from urllib.parse import urlparse
    return (urlparse(u).hostname or "").lower()


def official_url(c):
    """The entity's homepage if a source is the homepage, else its first source on its own domain, else None."""
    dom = OFFICIAL.get(c["id"])
    if not dom: return None
    own = [l["url"] for l in c["links"] if (host_of(l["url"]) == dom or host_of(l["url"]).endswith("." + dom))
           and "starkware" not in host_of(l["url"])]
    # sameAs names the entity itself, so it is the homepage of the domain one of its own sources is on
    return f"https://{dom}/" if own else None


def entity(c, node_id, company):
    n = {"@type": "Organization" if company and c["id"] not in PRODUCTS else "Thing", "@id": node_id, "name": c["name"]}
    o = official_url(c)
    if o: n["sameAs"] = [o]
    return n


def mentions(text, name):
    """Does a row's own text name this chain? Case-sensitive whole words, so NEAR is not 'near'."""
    return re.search(r"(?<![\w-])" + re.escape(name) + r"(?![\w-])", text) is not None


def sentence(t):
    """ONE COMPANY -> One company, the way app.js prints it."""
    return t[0] + t[1:].lower()


def by_name(c):
    return c["name"].lower()


# ---------- chains ----------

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


def fit_desc(body, checked, tail="Timeline and sources"):
    for s in (body + f" {tail}, checked {long_day(checked)}.", body + f" Checked {long_day(checked)}.", body):
        if len(s) <= 160: return s
    return clip(body)


def chain_desc(c, checked):
    """The answer without its 'Not yet.' lead, with the ticker after the name, plus the checked date if it fits."""
    tick = f" ({c['ticker']})" if c.get("ticker") and c["ticker"] != c["name"] else ""
    body = re.sub(r"^(Not fully yet|Not yet|Yes)\. ", "", answer(c)).replace(c["name"], c["name"] + tick, 1)
    return fit_desc(body, checked)


def order_key(c):
    k = {"live": 0, "target": 1, "none": 2}[c["fullKind"]]
    return (k, c["fullDate"] or "9999", c["name"])


# ---------- companies ----------

def co_label(c, s=None):
    s = s or c["status"]
    return "Live" if s == "live" else LABEL[s]


def co_date(c):
    """The date column, as app.js shows it."""
    if c["headlineKind"] != "live": return c["dateLabel"]
    return "Since " + c["dateLabel"] if c["sortDate"] else ("Partly live" if c["status"] != "live" else "Live")


def covers(c):
    p = c["protects"]
    return {"BOTH": "Key exchange and signatures", "BOTH PLANNED": "Key exchange and signatures, planned"}.get(p, sentence(p))


def plain_headline(c):
    h = re.sub(r"\bPQ\b", "post-quantum", c["headline"])
    return h[0].upper() + h[1:] + ("" if h.endswith(".") else ".")


def are(n):
    return "Are" if " and " in n else "Is"


def poss(n):
    return n + ("'" if n.endswith("s") else "'s")


def co_question(c):
    return f"{are(c['name'])} {c['name']} quantum safe?"


def co_answer(c):
    """First sentences on a company page: the status in the tracker's own words, then the row's headline.
    Never the `now` or `next` text, which can carry relative time ("within weeks")."""
    n, s = c["name"], c["status"]
    has = "have" if " and " in n else "has"
    since = f", since {c['dateLabel']}" if c["sortDate"] and "since" not in c["headline"] else ""
    if s == "live":
        out = f"{n} {has} post-quantum cryptography live for customers{since}."
    elif s == "in_progress" and c["headlineKind"] == "live":
        out = f"{n} {has} post-quantum cryptography partly live."
    elif s == "in_progress":
        out = f"{poss(n)} post-quantum work is in progress."
    elif s == "planned":
        out = f"Not yet. {n} {has} announced post-quantum plans, but nothing is live for customers."
    elif s == "research":
        out = f"{poss(n)} post-quantum work is at the research stage."
    else:
        out = f"{n} {has} no public post-quantum plan: none was found on its website or X account."
    if s != "no_public_plan" and not RELATIVE.search(c["headline"]):
        out += " " + plain_headline(c)
    if c["headlineKind"] == "target" and re.sub(r"^(Early|Mid|Late|By|End of) ", "", c["dateLabel"]) not in c["headline"]:
        out += f" The date it has set: {c['dateLabel']}."
    return out


def co_title(c):
    n, q, h = c["name"], co_question(c), c["headline"]
    cands = [] if RELATIVE.search(h) else [f"{q} {plain_headline(c)[:-1]}", f"{q} {h}", f"{n} post-quantum plan: {h}"]
    return next(t for t in cands + [q] if len(t) <= 60)


def co_desc(c, checked):
    return fit_desc(re.sub(r"^Not yet\. ", "", co_answer(c)), checked, "Sources")


def co_href(c):
    return href(NOPLAN) + "#" + c["id"] if c["status"] == "no_public_plan" else href("companies/" + c["id"])


def co_order(c):
    return (CO_RANK[c["status"]], by_name(c))


# ---------- key facts (home) ----------

def key_facts(R, I):
    """The home page's Key facts, one sentence each. app.js keyFacts() writes the same text; the prerender compares them."""
    n, m = len(R["chains"]), len(I["items"])
    names = lambda xs: andjoin(c["name"] for c in xs)
    sign = sorted([c for c in R["chains"] if c["status"] == "live"], key=by_name)
    full = sorted([c for c in R["chains"] if c["fullKind"] == "live"], key=by_name)
    dated = sorted([c for c in R["chains"] if c["fullKind"] == "target"], key=lambda c: (c["fullDate"], by_name(c)))
    first = [c for c in dated if c["fullDate"] == dated[0]["fullDate"]] if dated else []
    none = sorted([c for c in R["chains"] if c["fullKind"] == "none"], key=by_name)
    ilive = [c for c in I["items"] if c["status"] == "live"]
    noplan = [c for c in I["items"] if c["status"] == "no_public_plan"]
    ex = [c for c in I["items"] if "exchange" in c["category"]]
    exlive = sorted([c for c in ex if c["status"] == "live"], key=by_name)
    out = [
        f"{len(sign)} of the {n} chains tracked have post-quantum signing live for users on mainnet: {names(sign)}." if sign
        else f"None of the {n} chains tracked has post-quantum signing live for users on mainnet.",
        f"{len(full)} of the {n} chains tracked are fully post-quantum: {names(full)}." if full
        else f"None of the {n} chains tracked is fully post-quantum yet.",
        f"{len(dated)} chains have a published date for being fully post-quantum, in date order: {names(dated)}.",
        f"The first expected to be fully post-quantum {'are' if len(first) > 1 else 'is'} {andjoin(c['name'] + ' (' + inl(c['fullLabel']) + ')' for c in first)}." if first else "",
        f"{len(none)} chains have no published date for being fully post-quantum: {names(none)}.",
        f"{len(ilive)} of the {m} infrastructure companies tracked have post-quantum cryptography live for customers, and {len(noplan)} have no public plan.",
        f"{len(exlive)} of the {len(ex)} crypto exchanges tracked have post-quantum cryptography live for customers: {names(exlive)}." if exlive
        else f"None of the {len(ex)} crypto exchanges tracked has post-quantum cryptography live for customers.",
        f"Last updated {long_day(max(R['checked'], I['checked']))}.",
    ]
    return [x for x in out if x]


# ---------- page parts ----------

def og_file(kind, id_):
    return f"assets/og/{kind}/{id_}.png" if kind else "assets/og/home.png"


def head(title, desc, path, ld, og, extra="", canonical=True):
    u = url(path)
    ldj = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    img = SITE + "/" + og
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#ffffff">
{f'<link rel="canonical" href="{u}">' + chr(10) + f'<meta property="og:url" content="{u}">' if canonical else ""}
<meta property="og:type" content="website">
<meta property="og:site_name" content="postAIstatus.com">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:creator" content="@adiihq">
<meta name="twitter:image" content="{img}">
{extra}<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/icon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/Newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<script defer src="/_vercel/insights/script.js"></script>
<script type="application/ld+json">{ldj}</script>
</head>
<body class="page">
<div class="shell" id="top">
  <main>
"""


FOOTLINKS = ('<p class="footlinks"><a href="/method/">How each row is decided</a> / <a href="/">Chains</a> / '
             '<a href="/infrastructure/">Companies</a> / <a href="/faq/">FAQ</a> / <a href="https://x.com/adiihq">Corrections: DM on X</a></p>')


def foot(note, updated):
    return f"""    <footer class="notes">
      {note}
      <p class="checked">Last updated <time datetime="{updated}">{long_day(updated)}</time></p>
      {FOOTLINKS}
    </footer>
  </main>
</div>
</body></html>
"""


WEBSITE = {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "postAIstatus.com", "alternateName": "Post-quantum readiness tracker",
           "publisher": {"@id": SITE + "/#adithya"}, "author": {"@id": SITE + "/#adithya"}, "sameAs": [REPO]}


def graph(path, title, desc, modified, crumbs, extra=(), og=None):
    u = url(path)
    page = {"@type": "WebPage", "@id": u + "#page", "url": u, "name": title, "description": desc, "inLanguage": "en",
            "isPartOf": {"@id": SITE + "/#site"}, "author": {"@id": SITE + "/#adithya"}, "dateModified": modified,
            "breadcrumb": {"@id": u + "#crumbs"}}
    if og: page["primaryImageOfPage"] = {"@type": "ImageObject", "url": SITE + "/" + og, "width": 1200, "height": 630}
    return {"@context": "https://schema.org", "@graph": [
        WEBSITE,
        {"@type": "Person", "@id": SITE + "/#adithya", "name": "Adithya", "url": "https://x.com/adiihq", "sameAs": ["https://x.com/adiihq"]},
        page,
        {"@type": "BreadcrumbList", "@id": u + "#crumbs", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(crumbs)]},
        *extra]}


def item_list(name, items):
    return {"@type": "ItemList", "name": name, "numberOfItems": len(items),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": u} for i, (n, u) in enumerate(items)]}


def crumbs_html(crumbs):
    parts = [f'<a href="{href(p)}">{e(n)}</a>' for n, p in crumbs[:-1]] + [f'<span aria-current="page">{e(crumbs[-1][0])}</span>']
    return '<nav class="crumbs mono" aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>\n"


def links_html(c):
    return "<ul class=\"srcs\">" + "".join(f'<li><a href="{e(l["url"])}" rel="noopener">{e(l["title"])}</a></li>' for l in c["links"]) + "</ul>"


def chain_link(c):
    return f'<a href="{href("chains/" + c["id"])}">{e(c["name"])}</a>'


def co_link(c):
    return f'<a href="{co_href(c)}">{e(c["name"])}</a>'


def static_row(snapshot, rid):
    row = re.search(r'<details class="chain" id="%s">(<summary class="row-grid">.*?</summary>)' % re.escape(rid), snapshot, re.S).group(1)
    row = row.replace('<summary class="row-grid">', '<div class="row-grid">').replace("</summary>", "</div>").replace('src="assets/', 'src="/assets/')
    return f'<div class="chain static">{row}</div>'


def facts_html(facts):
    return '<dl class="facts">' + "".join(f'<div><dt class="mono sub">{k}</dt><dd>{v}</dd></div>' for k, v in facts) + "</dl>"


def block(title, body):
    return f"""    <section class="block">
      <h2 class="mono sub">{title}</h2>
      {body}
    </section>
"""


def nav(title, items):
    return f"""    <nav class="block next" aria-label="{e(title)}">
      <h2 class="mono sub">{e(title)}</h2>
      <ul>{"".join(f'<li><a href="{h_}">{e(t)}</a></li>' for t, h_ in items)}</ul>
    </nav>
"""


def by_line(text):
    return f'<p class="by">{text} A personal project by <a href="https://x.com/adiihq">Adithya</a>.</p>'


def md_doc(title, first, bullets, sections, page_path, checked):
    out = [f"# {title}", "", first, ""]
    if bullets: out += [f"- {b}" for b in bullets] + [""]
    for h_, body in sections:
        out += [f"## {h_}", "", *(body if isinstance(body, list) else [body]), ""]
    out += [f"Last updated: {checked}", f"Page: {url(page_path)}",
            f"From the post-quantum readiness tracker at {SITE}/, a personal project by Adithya (https://x.com/adiihq).", ""]
    return "\n".join(out)


def md_links(c):
    return [f"- [{l['title']}]({l['url']})" for l in c["links"]]


# ---------- build ----------

def build(snapshot, R, I, built=None, changes=()):
    """Return a dict: files {relative path: text}, qa (FAQ pairs), chains (sorted), pages [(path, lastmod)], og {png: spec}."""
    chains = sorted(R["chains"], key=order_key)
    byc = {c["id"]: c for c in chains}
    items = I["items"]
    rc, ic = R["checked"], I["checked"]
    both = max(rc, ic)
    note = re.search(r'<div class="note">.*?</p></div>', snapshot, re.S).group(0)
    chead = re.search(r'<div id="chains".*?(<div class="row-grid head">.*?)<div class="rows">', snapshot, re.S).group(1)
    ihead = re.search(r'<div id="infrastructure".*?(<div class="row-grid head">.*?)<div class="rows">', snapshot, re.S).group(1)
    out, pages, og = {}, [], {}
    home = ("Tracker", "")
    infra_crumb = ("Infrastructure", "infrastructure")
    paged = sorted([c for c in items if c["status"] != "no_public_plan"], key=co_order)
    noplan = sorted([c for c in items if c["status"] == "no_public_plan"], key=by_name)
    members = {k: sorted([c for c in items if k in c["category"]], key=co_order) for k in HUBS}
    cat_names = lambda c: ", ".join(CATS[k][0] for k in c["category"])
    edited = {}   # row name: the latest day the git history shows it changed
    for ch in changes:
        for n in ch["rows"]: edited[n] = max(edited.get(n, ""), ch["date"])

    def add(path, html, modified, og_spec, md=None):
        out[(path + "/" if path else "") + "index.html"] = html
        pages.append((path, modified))
        og.setdefault(og_spec[0], og_spec[1])
        if md: out[path + ".md"] = md

    HOME_OG = ("assets/og/home.png", {"title": "When does each chain and company go post-quantum?",
               "text": f"{len(chains)} blockchains and {len(items)} companies: what is live, the official dates, and a source for every row.",
               "logos": [f"/assets/logos/{i}.png" for i in ("bitcoin", "ethereum", "solana", "starknet", "coinbase", "binance", "cloudflare", "apple")]})
    og[HOME_OG[0]] = HOME_OG[1]
    hub_links = [(f"{HUBS[k]['crumb']}: {', '.join(c['name'] for c in members[k][:3])} and more", href(HUBS[k]["path"])) for k in HUBS]

    # /infrastructure/
    i0 = snapshot.find('<div id="infrastructure"'); i1 = snapshot.find('<footer class="notes">')
    panel = snapshot[i0:i1].rstrip()
    panel = panel.replace(' role="tabpanel" aria-labelledby="tab-infrastructure"', "").replace(' hidden=""', "")
    panel = panel.replace('src="assets/', 'src="/assets/')
    title = "Post-Quantum Readiness of Exchanges, Wallets and Big Tech"
    desc = clip(f"When Coinbase, Binance, Kraken, Cloudflare, Apple and {len(items) - 5} more companies go post-quantum: what is live, the official dates, and a source for every row.")
    crumbs = [home, infra_crumb]
    live = [c for c in items if c["status"] == "live"]
    add("infrastructure", head(title, desc, "infrastructure", graph("infrastructure", title, desc, ic, crumbs, og=HOME_OG[0], extra=[
            item_list("Infrastructure companies with their own page", [(c["name"], url("companies/" + c["id"])) for c in paged])]), HOME_OG[0])
        + crumbs_html(crumbs) + f"""    <section class="hero">
      <h1>When does infrastructure go post-AI/post-quantum?</h1>
      <p>{len(items)} exchanges, custodians, wallets, banks and tech companies: what each has live against quantum attacks, and the date it has set for the rest. {len(live)} have post-quantum protection live for customers now.</p>
      <p class="by">A personal project by <a href="https://x.com/adiihq">Adithya</a>. By type: <a href="{href(HUBS['exchange']['path'])}">exchanges</a>, <a href="{href(HUBS['custodian']['path'])}">custodians</a>, <a href="{href(HUBS['wallet']['path'])}">wallets</a> and <a href="{href(NOPLAN)}">companies with no public plan</a>. For blockchains, see <a href="/">the chain tracker</a> or the <a href="{href('faq')}">FAQ</a>.</p>
    </section>
    <section class="list" aria-label="Infrastructure">
      {panel}
    </section>
""" + foot(note, ic), ic, HOME_OG)

    # /chains/{id}/
    by_kind = {}
    for c in chains: by_kind.setdefault(c["fullKind"], []).append(c)
    live_sign = [c for c in chains if c["status"] == "live"]
    pair_slug = lambda a, b: f"{a}-vs-{b}"
    for idx, c in enumerate(chains):
        p = "chains/" + c["id"]
        title, desc = chain_title(c), chain_desc(c, rc)
        q = f"Is {c['name']} quantum safe?"
        crumbs = [home, (c["name"], p)]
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
        if c["fullKind"] == "target":
            earlier = [x for x in chains if x["fullKind"] == "target" and x["fullDate"] < c["fullDate"]]
            same = [x for x in chains if x["fullKind"] == "target" and x["fullDate"] == c["fullDate"] and x is not c]
            later = [x for x in chains if x["fullKind"] == "target" and x["fullDate"] > c["fullDate"]]
            cmp += (f" Of all {len(chains)} chains, {len(earlier)} have an earlier published date, {len(same)} the same date, "
                    f"{len(later)} a later one and {len(by_kind.get('none', []))} no date.")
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
        ogf = og_file("chains", c["id"])
        mod = max(rc, edited.get(c["name"], rc))   # the row's own last edit, if later than the check
        ld = graph(p, title, desc, mod, crumbs, og=ogf, extra=[entity(c, url(p) + "#chain", False)])
        ld["@graph"][2]["about"] = {"@id": url(p) + "#chain"}
        pairs = [(a, b) for a, b in PAIRS if c["id"] in (a, b)]
        rel = [x for x in sorted(items, key=co_order) if any(mentions(x[k], c["name"]) for k in ("headline", "now", "next"))]
        rel_html = ('<dl class="nowlist">' + "".join(f'<div><dt>{co_link(x)} <span class="sub">({e(co_label(x))})</span></dt><dd>'
                    + e(" ".join(x[k] if x[k].endswith(".") else x[k] + "." for k in ("headline", "now", "next") if mentions(x[k], c["name"]))) + "</dd></div>" for x in rel)
                    + "</dl>") if rel else ""
        more = [(f"Is {x['name']} quantum safe?", href("chains/" + x["id"])) for x in nb]
        more += [(f"{byc[a]['name']} vs {byc[b]['name']}, compared", href("compare/" + pair_slug(a, b))) for a, b in pairs]
        more += [(f"All {len(chains)} chains on one timeline", "/"), ("Post-quantum crypto FAQ", href("faq"))]
        html = head(title, desc, p, ld, ogf, md_link) + crumbs_html(crumbs) + f"""    <section class="hero">
      <img class="logo big" src="/assets/logos/{e(c['id'])}.png" alt="" width="48" height="48">
      <h1>{e(q)}</h1>
      <p class="answer">{e(answer(c))}</p>
      <p class="by">From a post-quantum readiness tracker of {len(chains)} blockchains, a personal project by <a href="https://x.com/adiihq">Adithya</a>. Checked {long_day(rc)}.</p>
    </section>
    {facts_html(facts)}
""" + block("Timeline to 2030", f'<div class="box">{chead}{static_row(snapshot, c["id"])}</div>') \
    + block("What is live now", f"<p>{e(c['now'])}</p>") \
    + block(f"When {e(c['name'])} is fully post-quantum", f"<p>{e(c['missing'])}{ms}</p>") \
    + block("Sources" if len(c["links"]) > 1 else "Source", links_html(c)) \
    + block("Compared with other chains", f"<p>{cmp}</p>") \
    + block("What the status means", status_html(c, R)) \
    + (block(f"Companies whose rows mention {e(c['name'])}", rel_html) if rel_html else "") \
    + nav("More chains", more) + foot(note, mod)
        md = "\n".join([
            f"# {q}", "", answer(c), "",
            f"- Status: {LABEL[c['status']]} ({R['statusRules'].get(c['status'], '')})",
            f"- Fully post-quantum: {c['fullLabel']}",
            *([f"- Earlier step: {c['milestone']['label']} ({long_day(c['milestone']['date'])})"] if c.get("milestone") else []),
            f"- In short: {c['headline']}",
            f"- Checked: {rc}", "", "## What is live now", "", c["now"], "",
            f"## When {c['name']} is fully post-quantum", "", c["missing"], "", "## Sources", "",
            *md_links(c), "",
            f"Last updated: {mod}", f"Page: {url(p)}", f"From the post-quantum readiness tracker at {SITE}/, a personal project by Adithya (https://x.com/adiihq).", ""])
        add(p, html, mod, (ogf, {"title": q, "text": answer(c), "logos": [f"/assets/logos/{c['id']}.png"], "status": LABEL[c["status"]]}), md)

    # /companies/{id}/
    for c in paged:
        p = "companies/" + c["id"]
        title, desc, q = co_title(c), co_desc(c, ic), co_question(c)
        hubk = next((k for k in c["category"] if k in HUBS), None)
        crumbs = [home, infra_crumb] + ([(HUBS[hubk]["crumb"], HUBS[hubk]["path"])] if hubk else []) + [(c["name"], p)]
        facts = [("Status", f'<span class="st {e(c["status"])}">{e(co_label(c))}</span>'),
                 ("Date", e(co_date(c))), ("Covers", e(covers(c))), ("Who can stop it", e(sentence(c["control"]))),
                 ("Type", e(cat_names(c))), ("In short", e(c["headline"]))]
        peers = []
        for k in c["category"]:
            ps = sorted([x for x in items if k in x["category"] and x is not c], key=co_order)
            if ps:
                peers.append(f"Other {CATS[k][1]} in this tracker: " + ", ".join(f"{co_link(x)} ({e(co_label(x))})" for x in ps) + ".")
        rel = [(t, h_) for t, h_ in hub_links]
        rel += [(f"All {len(noplan)} companies with no public plan", href(NOPLAN)), (f"All {len(items)} infrastructure companies on one timeline", href("infrastructure")),
                (f"All {len(chains)} blockchains on one timeline", "/"), ("Post-quantum crypto FAQ", href("faq"))]
        ogf = og_file("companies", c["id"])
        mod = max(ic, edited.get(c["name"], ic))
        ld = graph(p, title, desc, mod, crumbs, og=ogf, extra=[entity(c, url(p) + "#company", True)])
        named = [x for x in chains if any(mentions(c[k], x["name"]) for k in ("headline", "now", "next"))]
        ld["@graph"][2]["about"] = {"@id": url(p) + "#company"}
        md_link = f'<link rel="alternate" type="text/markdown" href="/{p}.md" title="Markdown version for agents">\n'
        html = head(title, desc, p, ld, ogf, md_link) + crumbs_html(crumbs) + f"""    <section class="hero">
      <img class="logo big" src="/assets/logos/{e(c['id'])}.png" alt="" width="48" height="48">
      <h1>{e(q)}</h1>
      <p class="answer">{e(co_answer(c))}</p>
      <p class="by">From a post-quantum readiness tracker of {len(items)} infrastructure companies and {len(chains)} blockchains, a personal project by <a href="https://x.com/adiihq">Adithya</a>. Checked {long_day(ic)}.</p>
    </section>
    {facts_html(facts)}
""" + block("Timeline to 2030", f'<div class="box">{ihead}{static_row(snapshot, "infra-" + c["id"])}</div>') \
    + block("What is live now", f"<p>{e(c['now'])}</p>") \
    + block("What is next", f"<p>{e(c['next'])}{'' if c['next'].endswith('.') else '.'}</p>") \
    + block("Sources" if len(c["links"]) > 1 else "Source", links_html(c)) \
    + (block("Compared with others", "".join(f"<p>{x}</p>" for x in peers)) if peers else "") \
    + (block("Chains this row mentions", "<p>" + ", ".join(f"{chain_link(x)} ({e(LABEL[x['status']])}, fully post-quantum: {e(x['fullLabel'])})" for x in named) + ".</p>") if named else "") \
    + nav("More", rel) + foot(note, mod)
        md = md_doc(q, co_answer(c), [f"Status: {co_label(c)} ({CO_RULES[c['status']]})", f"Date: {co_date(c)}", f"Covers: {covers(c)}",
                                      f"Who can stop it: {sentence(c['control'])}", f"Type: {cat_names(c)}", f"In short: {c['headline']}", f"Checked: {ic}"],
                    [("What is live now", c["now"]), ("What is next", c["next"]), ("Sources", md_links(c))], p, mod)
        add(p, html, mod, (ogf, {"title": q, "text": co_answer(c), "logos": [f"/assets/logos/{c['id']}.png"], "status": co_label(c)}), md)

    # /companies/no-public-plan/
    p = NOPLAN
    title = "Companies With No Public Post-Quantum Plan"
    first = f"{len(noplan)} of the {len(items)} infrastructure companies tracked have no public post-quantum plan: {andjoin(c['name'] for c in noplan)}."
    desc = fit_desc(f"{len(noplan)} of {len(items)} companies tracked, including {andjoin(c['name'] for c in noplan[:3])}, have no post-quantum plan on their website or X account.", ic, "Sources for each")
    crumbs = [home, infra_crumb, ("No public plan", p)]
    ogf = og_file("companies", "no-public-plan")
    rows = "".join(f"""    <section class="block co" id="{e(c['id'])}">
      <h2 class="co-name"><img class="logo" src="/assets/logos/{e(c['id'])}.png" alt="" width="32" height="32" loading="lazy">{e(c['name'])}</h2>
      <p class="mono sub">{e(cat_names(c))} / Who can stop it: {e(sentence(c['control']))}</p>
      <p>{e(c['now'])}</p>
      {links_html(c)}
    </section>
""" for c in noplan)
    html = head(title, desc, p, graph(p, title, desc, ic, crumbs, og=ogf, extra=[item_list("Companies with no public post-quantum plan", [(c["name"], url(p) + "#" + c["id"]) for c in noplan])]), ogf, f'<link rel="alternate" type="text/markdown" href="/{p}.md" title="Markdown version for agents">\n') \
        + crumbs_html(crumbs) + f"""    <section class="hero">
      <h1>Which companies have no public post-quantum plan?</h1>
      <p class="answer">{e(first)}</p>
      <p>"No plan found" means no post-quantum plan was found on the company's website or X account when the row was checked. Each row links to the pages that were checked. A company leaves this list when it publishes a plan.</p>
      {by_line(f"Checked {long_day(ic)}.")}
    </section>
""" + rows + nav("More", hub_links + [(f"All {len(items)} infrastructure companies on one timeline", href("infrastructure")), ("Post-quantum crypto FAQ", href("faq"))]) + foot(note, ic)
    md = md_doc("Which companies have no public post-quantum plan?", first, [],
                [(c["name"], [f"Type: {cat_names(c)}. Who can stop it: {sentence(c['control'])}.", "", c["now"], "", *md_links(c)]) for c in noplan], p, ic)
    add(p, html, ic, (ogf, {"title": "Which companies have no public post-quantum plan?", "text": first,
                             "logos": [f"/assets/logos/{c['id']}.png" for c in noplan[:8]]}), md)

    # /companies/{exchanges,custodians,wallets}/
    PHRASE = {"live": ("has post-quantum cryptography live for customers", "have post-quantum cryptography live for customers"),
              "in_progress": ("has work in progress", "have work in progress"), "planned": ("has announced plans", "have announced plans"),
              "research": ("is at the research stage", "are at the research stage"), "no_public_plan": ("has no public plan", "have no public plan")}
    for k, hub in HUBS.items():
        ms_ = members[k]
        p, plural = hub["path"], CATS[k][1]
        names3 = []   # up to three names, in list order, skipping any that would push the title past 60 characters
        for c in ms_:
            if len(names3) < 3 and len(f"{hub['lead']}: {andjoin(names3 + [c['name']])}") <= 60: names3.append(c["name"])
        title = f"{hub['lead']}: {andjoin(names3)}" if names3 else hub["lead"]
        livem = [c for c in ms_ if c["status"] == "live"]
        s1 = (f"{len(livem)} of the {len(ms_)} {plural} tracked here {PHRASE['live'][len(livem) > 1]}: {andjoin(c['name'] for c in livem)}." if livem
              else f"None of the {len(ms_)} {plural} tracked here has post-quantum cryptography live for customers.")
        rest = []
        for s in ("in_progress", "planned", "research", "no_public_plan"):
            g = [c for c in ms_ if c["status"] == s]
            if g: rest.append(f"{andjoin(c['name'] for c in g)} {PHRASE[s][len(g) > 1]}")
        first = s1 + (" " + "; ".join(rest) + "." if rest else "")
        desc = fit_desc(first, ic, "Sources")
        crumbs = [home, infra_crumb, (hub["crumb"], p)]
        ogf = og_file("companies", p.split("/")[1])
        also = [f"{c['name']} is also listed with the {andjoin(CATS[x][1] for x in c['category'] if x != k)}" for c in ms_ if len(c["category"]) > 1]
        table = ('<div class="tablewrap"><table class="cmp hub"><thead><tr><th scope="col">Company</th><th scope="col">Status</th><th scope="col">Date</th><th scope="col">In short</th></tr></thead><tbody>'
                 + "".join(f'<tr><th scope="row">{co_link(c)}</th><td><span class="st {e(c["status"])}">{e(co_label(c))}</span></td><td>{e(co_date(c))}</td><td>{e(c["headline"])}</td></tr>' for c in ms_)
                 + "</tbody></table></div>")
        nowlist = '<dl class="nowlist">' + "".join(f'<div><dt>{co_link(c)}</dt><dd>{e(c["now"])}</dd></div>' for c in ms_) + "</dl>"
        html = head(title, desc, p, graph(p, title, desc, ic, crumbs, og=ogf, extra=[item_list(hub["h1"], [(c["name"], SITE + co_href(c)) for c in ms_])]), ogf,
                    f'<link rel="alternate" type="text/markdown" href="/{p}.md" title="Markdown version for agents">\n') \
            + crumbs_html(crumbs) + f"""    <section class="hero">
      <h1>{e(hub['h1'])}</h1>
      <p class="answer">{e(first)}</p>
      {by_line(f"From a post-quantum readiness tracker of {len(items)} infrastructure companies. Checked {long_day(ic)}.")}
    </section>
""" + block(f"{len(ms_)} {plural}", table) \
    + block("Timeline to 2030", f'<div class="box">{ihead}' + "".join(static_row(snapshot, "infra-" + c["id"]) for c in ms_) + "</div>") \
    + block("What is live now", nowlist) \
    + (block("Note", f"<p>{e('; '.join(also))}, because {'its row covers' if len(also) == 1 else 'their rows cover'} more than one role.</p>") if also else "") \
    + nav("More", [x for x in hub_links if x[1] != href(p)] + [(f"All {len(noplan)} companies with no public plan", href(NOPLAN)),
                   (f"All {len(items)} infrastructure companies on one timeline", href("infrastructure")), ("Post-quantum crypto FAQ", href("faq"))]) + foot(note, ic)
        md = md_doc(hub["h1"], first, [],
                    [(c["name"], [f"Status: {co_label(c)}. Date: {co_date(c)}. In short: {c['headline']}.", "", c["now"], "", *md_links(c),
                                  "", f"Page: {SITE}{co_href(c)}"]) for c in ms_], p, ic)
        add(p, html, ic, (ogf, {"title": hub["h1"], "text": s1, "logos": [f"/assets/logos/{c['id']}.png" for c in ms_[:8]]}), md)

    # /compare/{a}-vs-{b}/ and /compare/
    verdicts = {}
    for a_id, b_id in PAIRS:
        a, b = byc[a_id], byc[b_id]
        slug = pair_slug(a_id, b_id); p = "compare/" + slug
        v = verdict(a, b, R)
        verdicts[slug] = v
        title = f"{a['name']} vs {b['name']} Quantum Resistance: Dates Compared"
        h1 = f"{a['name']} vs {b['name']}: quantum resistance compared"
        desc = fit_desc(v[0] + (" " + v[1] if len(v) > 1 else ""), rc, "Sources")
        crumbs = [home, ("Compare", "compare"), (f"{a['name']} vs {b['name']}", p)]
        ogf = og_file("compare", slug)
        rows_ = [("Status", lambda x: f'<span class="st {e(x["status"])}">{e(LABEL[x["status"]])}</span> <span class="sub">({e(R["statusRules"].get(x["status"], ""))})</span>'),
                 ("Fully post-quantum", lambda x: e(x["fullLabel"])),
                 ("Earlier step", lambda x: f'{e(x["milestone"]["label"])} ({e(long_day(x["milestone"]["date"]))})' if x.get("milestone") else '<span class="sub">None in the data</span>'),
                 ("In short", lambda x: e(x["headline"])), ("Latest", lambda x: e(x["now"])),
                 ("When fully post-quantum", lambda x: e(x["missing"])), ("Sources", links_html)]
        table = (f'<div class="tablewrap"><table class="cmp"><thead><tr><td></td>'
                 + "".join(f'<th scope="col"><a href="{href("chains/" + x["id"])}"><img class="logo" src="/assets/logos/{e(x["id"])}.png" alt="" width="24" height="24">{e(x["name"])}</a></th>' for x in (a, b))
                 + "</tr></thead><tbody>" + "".join(f'<tr><th scope="row" class="mono sub">{n}</th><td>{f(a)}</td><td>{f(b)}</td></tr>' for n, f in rows_) + "</tbody></table></div>")
        others = [(f"{byc[x]['name']} vs {byc[y]['name']}", href("compare/" + pair_slug(x, y))) for x, y in PAIRS if (x, y) != (a_id, b_id)]
        ld = graph(p, title, desc, rc, crumbs, og=ogf, extra=[{"@type": "Thing", "@id": url("chains/" + x["id"]) + "#chain", "name": x["name"], "url": url("chains/" + x["id"])} for x in (a, b)])
        ld["@graph"][2]["about"] = [{"@id": url("chains/" + x["id"]) + "#chain"} for x in (a, b)]
        html = head(title, desc, p, ld, ogf, f'<link rel="alternate" type="text/markdown" href="/{p}.md" title="Markdown version for agents">\n') + crumbs_html(crumbs) + f"""    <section class="hero">
      <h1>{e(h1)}</h1>
      <p class="answer">{e(" ".join(v))}</p>
      {by_line(f"Built from the two rows of a post-quantum readiness tracker of {len(chains)} blockchains. It compares published dates and status only. Checked {long_day(rc)}.")}
    </section>
""" + block("Side by side", table) \
    + block("Timeline to 2030, same axis", f'<div class="box">{chead}{static_row(snapshot, a_id)}{static_row(snapshot, b_id)}</div>') \
    + nav("More", [(f"Is {a['name']} quantum safe?", href("chains/" + a_id)), (f"Is {b['name']} quantum safe?", href("chains/" + b_id))] + others
          + [("All comparisons", href("compare")), (f"All {len(chains)} chains on one timeline", "/"), ("Post-quantum crypto FAQ", href("faq"))]) + foot(note, rc)
        md = md_doc(h1, " ".join(v), [],
                    [(x["name"], [f"- Status: {LABEL[x['status']]} ({R['statusRules'].get(x['status'], '')})", f"- Fully post-quantum: {x['fullLabel']}",
                                  *([f"- Earlier step: {x['milestone']['label']} ({long_day(x['milestone']['date'])})"] if x.get("milestone") else []),
                                  f"- In short: {x['headline']}", f"- Latest: {x['now']}", f"- When fully post-quantum: {x['missing']}", "", "Sources:", "", *md_links(x),
                                  "", f"Page: {url('chains/' + x['id'])}"]) for x in (a, b)], p, rc)
        add(p, html, rc, (ogf, {"title": h1, "text": v[0], "logos": [f"/assets/logos/{a_id}.png", f"/assets/logos/{b_id}.png"]}), md)

    p = "compare"
    title = "Post-Quantum Readiness Compared: Bitcoin, Ethereum, Solana"
    first = f"{len(PAIRS)} comparisons, each built from the two chains' rows in the tracker: published dates for being fully post-quantum, status, and sources."
    desc = fit_desc("Bitcoin vs Ethereum, Ethereum vs Solana and Bitcoin vs Solana: published post-quantum dates and status side by side.", rc, "Sources")
    crumbs = [home, ("Compare", p)]
    lis = "".join(f'      <div class="qa"><h2><a href="{href("compare/" + pair_slug(x, y))}">{e(byc[x]["name"])} vs {e(byc[y]["name"])}</a></h2><p>{e(" ".join(verdicts[pair_slug(x, y)]))}</p></div>\n' for x, y in PAIRS)
    html = head(title, desc, p, graph(p, title, desc, rc, crumbs, og=HOME_OG[0], extra=[item_list("Chain comparisons", [(f"{byc[x]['name']} vs {byc[y]['name']}", url("compare/" + pair_slug(x, y))) for x, y in PAIRS])]), HOME_OG[0]) \
        + crumbs_html(crumbs) + f"""    <section class="hero">
      <h1>Post-quantum readiness, chain against chain</h1>
      <p class="answer">{e(first)}</p>
      {by_line(f"Checked {long_day(rc)}.")}
    </section>
    <section class="faq">
{lis}    </section>
""" + nav("More", [(f"All {len(chains)} chains on one timeline", "/"), ("Post-quantum crypto FAQ", href("faq"))]) + foot(note, rc)
    add(p, html, rc, HOME_OG)

    # /faq/
    full = [c for c in chains if c["fullKind"] == "live"]
    dated, undated = by_kind.get("target", []), by_kind.get("none", [])
    ilive = [c for c in items if c["status"] == "live"]
    ex = members["exchange"]
    green_rule = "live now, or officially targeted by the end of March 2027"
    first = [c for c in dated if c["fullDate"] == dated[0]["fullDate"]] if dated else []
    btc, eth = byc.get("bitcoin"), byc.get("ethereum")
    qa = [
        ("Which blockchains are post-quantum secure?",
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
         f"{e(answer(btc))} {e(btc['now'])} The next step in the data: {e(btc['headline'])}. More on the {chain_link(btc)} page, and in <a href=\"{href('compare/bitcoin-vs-ethereum')}\">Bitcoin vs Ethereum</a>."))
    if eth: qa.append(("Is Ethereum quantum safe?",
         f"{e(answer(eth))} {e(eth['missing'])}" + (f" An earlier step: {e(eth['milestone']['label'])}, by {e(long_day(eth['milestone']['date']))}." if eth.get("milestone") else "") + f" More on the {chain_link(eth)} page."))
    sol = byc.get("solana")
    byi = {c["id"]: c for c in items}
    hw = [byi[k] for k in ("ledger", "trezor") if k in byi]
    cb = byi.get("coinbase")
    # questions in the words people use, not the category's (from the openaeo method); answers only from the data
    qa.insert(0, ("Is my crypto safe from quantum computers?",
         f"It depends on the chain it is on. "
         + (f"{len(full)} of the {len(chains)} chains tracked are fully post-quantum. " if full else f"None of the {len(chains)} chains tracked is fully post-quantum yet. ")
         + (f"On {' and '.join(chain_link(c) for c in live_sign)}, users can already sign with post-quantum signatures. " if live_sign else "")
         + f"{len(dated)} chains have a date for being fully post-quantum and {len(undated)} have none. Each chain's page says what is live and what is next."))
    if sol: qa.append(("Is Solana quantum resistant?",
         f"{e(answer(sol))} {e(sol['now'])} More on the {chain_link(sol)} page."))
    qa.append(("How can I check whether a blockchain is ready for quantum computers?",
         f"Look it up here: each of the {len(chains)} chains has a page with its status, its date for being fully post-quantum and links to its sources. "
         + ", ".join(chain_link(c) for c in chains) + "."))
    if hw: qa.append(("Are hardware wallets like Ledger and Trezor quantum safe?",
         " ".join(f"{co_link(c)}: {e(c['headline'])}{'' if c['headline'].endswith('.') else '.'}" for c in hw)
         + f" See <a href=\"{href(HUBS['wallet']['path'])}\">all {len(members['wallet'])} wallets</a>."))
    if cb: qa.append(("Is Coinbase preparing for quantum computers?",
         f"{co_link(cb)}: {e(cb['headline'])}{'' if cb['headline'].endswith('.') else '.'} {e(cb['now'])}"))
    qa += [
        ("Which crypto exchanges are post-quantum ready?",
         " ".join(f"{co_link(c)}: {e(c['headline'])}{'' if c['headline'].endswith('.') else '.'}" for c in ex)
         + (" None of them has a published date." if all(c["headlineKind"] != "target" for c in ex) else "")
         + f" See <a href=\"{href(HUBS['exchange']['path'])}\">all {len(ex)} exchanges</a> or <a href=\"{href('infrastructure')}\">all {len(items)} companies</a>."),
        ("Which companies already have post-quantum protection live?",
         ", ".join(co_link(c) for c in ilive) + f". Each row on the <a href=\"{href('infrastructure')}\">infrastructure page</a> says what is covered."),
        ("What does \"Signing live\" mean?",
         f"Users can sign on mainnet with post-quantum signatures. It covers user signatures only. A chain can have signing live and still have no date for being fully post-quantum."),
        ("What do the green and red dates mean?",
         f"A green date means {green_rule}. A red date means later than March 2027, or no date. The same rule is used for every row."),
        ("Who makes this tracker, and how is it checked?",
         f"It is a personal project by <a href=\"https://x.com/adiihq\">Adithya</a>. Every row links to its sources, and the data was last checked on {long_day(both)}. If something is wrong, a DM on X gets it fixed. <a href=\"{href('method')}\">How each row is decided</a>."),
    ]
    title = "Post-Quantum Crypto FAQ: Which Chains Are Ready?"
    desc = clip(f"Which blockchains are post-quantum secure, which have signing live, and when Bitcoin and Ethereum get there. Answers from a tracker of {len(chains)} chains and {len(items)} companies.")
    crumbs = [home, ("FAQ", "faq")]
    plain = lambda s: H.unescape(re.sub(r"<[^>]+>", "", s))
    faq_ld = {"@type": "FAQPage", "@id": url("faq") + "#faq", "mainEntity": [
        {"@type": "Question", "name": q_, "acceptedAnswer": {"@type": "Answer", "text": plain(a_)}} for q_, a_ in qa]}
    add("faq", head(title, desc, "faq", graph("faq", title, desc, both, crumbs, extra=[faq_ld], og=HOME_OG[0]), HOME_OG[0]) + crumbs_html(crumbs) + f"""    <section class="hero">
      <h1>Post-quantum crypto FAQ</h1>
      <p>Short answers about when blockchains and the companies around them go post-quantum. Every answer comes from the tracker's data, checked {long_day(both)}.</p>
    </section>
    <section class="faq">
""" + "".join(f'      <div class="qa"><h2>{e(q_)}</h2><p>{a_}</p></div>\n' for q_, a_ in qa) + """    </section>
""" + foot(note, both), both, HOME_OG)
    full_note = re.search(r'<p class="full">(.*?)</p>', snapshot, re.S)
    method_and_404(add, out, dict(R, _full_note=full_note.group(1).strip() if full_note else ""), I, chains, items, note, both, rc, ic, HOME_OG, changes, home)
    return {"files": out, "qa": qa, "chains": chains, "changes": list(changes), "pages": pages, "og": og, "paged": paged, "noplan": noplan, "members": members}


# ---------- method page, 404, status explainer ----------

CHAIN_GREEN, CHAIN_RED = "live now, or officially targeted by the end of March 2027", "later than March 2027, or no date"
CO_GREEN, CO_RED = "live, or officially targeted by the end of March 2027", "later, or no official date"
GREY = "not established from the sources I checked"
CO_ORDER = "Crypto companies first, starting with seven I chose. The rest go live first, then dated, then no date."


def tone(kind, end, label):
    """The same colour rule app.js uses."""
    if kind == "live" or (kind == "target" and end and end <= "2027-03-31"): return "green"
    return "grey" if label == "Not established" else "red"


def status_html(c, R):
    t = tone(c["fullKind"], c["fullDate"], c["fullLabel"])
    if c["fullKind"] == "target":
        date_s = (f"The timeline shows {e(c['fullLabel'])} as the date {e(c['name'])} is targeted to be fully post-quantum. "
                  f"The bar ends on the last day of that period.")
    elif c["fullKind"] == "live":
        date_s = f"{e(c['name'])} is fully post-quantum, so the timeline shows it as live."
    else:
        date_s = f"{e(c['name'])} has no published date for being fully post-quantum, so the timeline shows No date."
    rule = {"green": CHAIN_GREEN, "red": CHAIN_RED, "grey": GREY}[t]
    return (f'<p><span class="st {e(c["status"])}">{e(LABEL[c["status"]])}</span> means {e(R["statusRules"].get(c["status"], ""))}. '
            f'"Signing live" covers user signatures only.</p><p>{date_s} The date is {t}: {rule}. '
            f'<a href="{href("method")}">How each row is decided</a>.</p>')


def method_and_404(add, out, R, I, chains, items, note, both, rc, ic, HOME_OG, changes, home):
    links = [(c, l) for c in chains + items for l in c["links"]]
    on_x = sum(host_of(l["url"]) in ("x.com", "twitter.com") for _, l in links)
    on_gh = sum(host_of(l["url"]).endswith("github.com") for _, l in links)
    own = sum(1 for c, l in links if official_url({"id": c["id"], "links": [l]}))
    multi = sum(len(c["links"]) > 1 for c in chains + items)
    present = lambda key: [v for v in dict.fromkeys(c[key] for c in items)]
    p = "method"
    title = "How the Post-Quantum Readiness Tracker Decides Each Row"
    first = (f"Each row in this post-quantum readiness tracker shows a status and a date taken from the sources linked under it. "
             f"Both lists were last checked on {long_day(both)}.")
    desc = fit_desc("How each row is decided: what fully post-quantum, signing live and live mean, the green and red date rule, what counts as a source, and how to send a correction.", both, "Checked")
    crumbs = [home, ("How each row is decided", p)]
    st = lambda rules, lab: "<ul class=\"rulelist\">" + "".join(f'<li><span class="st {e(k)}">{e(lab(k))}</span> {e(v)}</li>' for k, v in rules.items()) + "</ul>"
    ch = "".join(f'<li><time datetime="{x["date"]}">{long_day(x["date"])}</time>: {e(x["text"])}</li>' for x in changes)
    body = (
        block("Chains", f"""<p>{R.get("_full_note", "")} A chain with no published date shows No date.</p>
      <p>The status is about user signatures only:</p>
      {st(R["statusRules"], lambda k: LABEL[k])}
      <p>{e(R["orderRule"])}</p>""")
        + block("Companies", f"""<p>Each company has one date: the date it has set, "Since" a date when it is already live, or "Partly live". The status says what customers can use:</p>
      {st({k: v for k, v in CO_RULES.items() if any(c["status"] == k for c in items)}, lambda k: co_label({"status": k}))}
      <p>"Covers" says which part the row is about: key exchange, signatures, or both. "Who can stop it" says who could halt the change: {e(", ".join(sentence(v) for v in present("control")))}. The view behind that column is on the <a href="{href('infrastructure')}">infrastructure page</a>.</p>
      <p>{e(CO_ORDER)}</p>""")
        + block("Green and red dates", f"""<p>The same rule colours every row. For chains, a green date means {CHAIN_GREEN}; a red date means {CHAIN_RED}. For companies, green means {CO_GREEN}; red means {CO_RED}. A grey date means {GREY}.</p>""")
        + block("What counts as a source", f"""<p>Every row links at least one source, and a row shows a date only when a source gives one. There are {len(links)} source links across {len(chains) + len(items)} rows; {multi} rows have more than one. {own} of the links are on the project's or company's own website, {on_x} are posts on X and {on_gh} are on GitHub. A company is marked "No plan found" when no post-quantum plan was found on its website or X account.</p>
      <p>Every page lists its own sources. All of them are in <a href="/data.json">data.json</a>, and the full list is in <a href="/index.md">index.md</a>.</p>""")
        + block("How often it is checked", f"""<p>{f"Both lists were last checked on {long_day(rc)}" if rc == ic else f"Chains were last checked on {long_day(rc)} and companies on {long_day(ic)}"}. Each page's "Last updated" date is the checked date of the data it shows. Every change to the data files is listed below, newest first.</p>""")
        + (block("Changes", f'<ul class="changes">{ch}</ul><p class="sub">From the history of the data files: the date, and which rows changed.</p>') if changes else "")
        + block("Corrections", """<p>If a row is wrong or out of date, send a DM to <a href="https://x.com/adiihq">Adithya on X</a> with the row and a source. In the words of the note on every page: "If you spot a mistake, please DM me and I'll fix it."</p>""")
        + block("Who runs it", """<p>A personal project by <a href="https://x.com/adiihq">Adithya</a>. <a href="https://x.com/0xstark/status/2128858614626766960">Josh Stark</a> posted about wanting a quantum-readiness tracker, and <a href="https://x.com/binji_x/status/2128872332823257295">binji</a> replied that it should cover infrastructure too. The data is free to reuse under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, and the code is MIT licensed.</p>""")
    )
    html = head(title, desc, p, graph(p, title, desc, both, crumbs, og=HOME_OG[0]), HOME_OG[0]) + crumbs_html(crumbs) + f"""    <section class="hero">
      <h1>How each row is decided</h1>
      <p class="answer">{e(first)}</p>
      {by_line(f"Checked {long_day(both)}.")}
    </section>
""" + body + nav("More", [(f"All {len(chains)} chains on one timeline", "/"), (f"All {len(items)} companies", href("infrastructure")), ("Post-quantum crypto FAQ", href("faq"))]) + foot(note, both)
    add(p, html, both, HOME_OG)

    # /404.html: same look, no canonical, served with status 404 by vercel.json
    t404 = "Page Not Found: Post-Quantum Readiness Tracker"
    d404 = "This page does not exist. The tracker covers when blockchains and crypto companies go post-quantum."
    links404 = [(f"All {len(chains)} chains on one timeline", "/"), (f"All {len(items)} companies", href("infrastructure")),
                ("Crypto exchanges", href(HUBS["exchange"]["path"])), ("Crypto custodians", href(HUBS["custodian"]["path"])),
                ("Crypto wallets", href(HUBS["wallet"]["path"])), ("Chain comparisons", href("compare")),
                ("Post-quantum crypto FAQ", href("faq")), ("How each row is decided", href("method"))]
    ld404 = {"@context": "https://schema.org", "@graph": [WEBSITE]}
    out["404.html"] = head(t404, d404, "", ld404, HOME_OG[0], canonical=False) + """    <section class="hero">
      <h1>Page not found</h1>
      <p class="answer">This page does not exist. These do:</p>
    </section>
""" + nav("Pages", links404) + foot(note, both)


def verdict(a, b, R):
    """Sentences comparing two chains on published dates and status only. No 'safer', no 'ahead'."""
    out = []
    ka, kb = a["fullKind"], b["fullKind"]
    if ka == "live" and kb == "live":
        out.append(f"Both {a['name']} and {b['name']} are fully post-quantum.")
    elif "live" in (ka, kb):
        x, y = (a, b) if ka == "live" else (b, a)
        out.append(f"{x['name']} is fully post-quantum; {y['name']} is not.")
    elif ka == kb == "target":
        if a["fullDate"] == b["fullDate"]:
            out.append(f"{a['name']} and {b['name']} have published the same period for being fully post-quantum: {inl(a['fullLabel'])} and {inl(b['fullLabel'])}.")
        else:
            x, y = sorted((a, b), key=lambda c: c["fullDate"])
            out.append(f"{x['name']}'s published date for being fully post-quantum ({inl(x['fullLabel'])}) is earlier than {y['name']}'s ({inl(y['fullLabel'])}).")
    elif "target" in (ka, kb):
        x, y = (a, b) if ka == "target" else (b, a)
        out.append(f"{x['name']} has a published date for being fully post-quantum ({inl(x['fullLabel'])}); {y['name']} has none.")
    else:
        out.append(f"Neither {a['name']} nor {b['name']} has published a date for being fully post-quantum.")
    if a["status"] == b["status"]:
        rule = R["statusRules"].get(a["status"], "")
        out.append(f"On both, users can already sign with post-quantum signatures on mainnet." if a["status"] == "live"
                   else f"Both are marked {LABEL[a['status']]} ({rule}), so on neither can users sign with post-quantum signatures on mainnet yet.")
    else:
        out.append(f"{a['name']} is marked {LABEL[a['status']]} ({R['statusRules'].get(a['status'], '')}); {b['name']} is marked {LABEL[b['status']]} ({R['statusRules'].get(b['status'], '')}).")
    for x, y in ((a, b), (b, a)):
        if x.get("milestone"):
            s = f"{x['name']} also has an earlier step, the {x['milestone']['label']}, by {long_day(x['milestone']['date'])}"
            if y["fullDate"] == x["milestone"]["date"]: s += f", the same date as {y['name']}'s full target"
            out.append(s + ".")
    return out


# ---------- checks ----------

class Meta(HTMLParser):
    def __init__(self):
        super().__init__(); self.title = None; self.desc = None; self.canon = None; self.hrefs = []; self._t = False; self.ld = []; self._ld = False
        self.metas = {}
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "title": self._t = True; self.title = ""
        if tag == "meta":
            k = a.get("name") or a.get("property")
            if k: self.metas.setdefault(k, a.get("content"))
            if a.get("name") == "description": self.desc = a.get("content")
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


def graph_nodes(m):
    return [g for x in m.ld for g in json.loads(x).get("@graph", [])]


DIRS = r"(chains|companies|compare)/[^/.#]+|infrastructure|faq|compare|method"


def check_page(path, text, exists=None):
    """Checks for one HTML page, local or fetched. path is the file path (x/index.html).
    exists(href) -> bool turns on the local link and image checks."""
    bad = []
    if "\u2014" in text or "\u2013" in text: bad.append(f"{path}: dash")
    m = Meta(); m.feed(text)
    is404 = path == "404.html"
    want = None if is404 else url(path[:-len("index.html")].rstrip("/"))
    if m.canon != want: bad.append(f"{path}: canonical {m.canon} != {want}")
    if not m.title or len(m.title) > 60: bad.append(f"{path}: title length {len(m.title or '')}")
    if not m.desc or len(m.desc) > 160: bad.append(f"{path}: description length {len(m.desc or '')}")
    if m.metas.get("og:title") != m.title: bad.append(f"{path}: og:title differs from title")
    for k in ("og:site_name", "twitter:creator", "og:image", "twitter:image"):
        if not m.metas.get(k): bad.append(f"{path}: no {k}")
    rob = (m.metas.get("robots") or "").lower()
    if "max-image-preview:large" not in rob: bad.append(f"{path}: robots meta lacks max-image-preview:large")
    if re.search(r"noindex|nosnippet", text, re.I): bad.append(f"{path}: noindex or nosnippet")
    for s, what in [(m.title, "title"), (m.desc, "description")]:
        if s and RELATIVE.search(s): bad.append(f"{path}: relative time in {what}")
    try: nodes = graph_nodes(m)
    except Exception as x: bad.append(f"{path}: JSON-LD {x}"); nodes = []
    if not m.ld: bad.append(f"{path}: no JSON-LD")
    t = visible(text)
    for w in [r"\bNone\b(?! of| in the data)", r"\bnull\b", r"\bundefined\b", r"\(\)", r"\bNaN\b"]:
        if re.search(w, t): bad.append(f"{path}: {w} in text")
    for leak in [r"\*\*\w", r"\]\(http", r"^\s*#+ ", r"\| ---"]:
        if re.search(leak, t, re.M): bad.append(f"{path}: leaked markdown {leak}")
    if "needs JavaScript" in t: bad.append(f"{path}: noscript claim")
    if "StarkWare" in t.replace("starkware.co", ""): bad.append(f"{path}: StarkWare in visible text")
    ans = re.search(r'<p class="answer">(.*?)</p>', text, re.S)
    if ans and RELATIVE.search(ans.group(1)): bad.append(f"{path}: relative time in first sentence")
    site_node = next((g for g in nodes if g.get("@type") == "WebSite"), None)
    if not site_node or site_node.get("publisher", {}).get("@id") != SITE + "/#adithya" or REPO not in site_node.get("sameAs", []):
        bad.append(f"{path}: WebSite node lacks publisher Adithya or the repo in sameAs")
    if any(g.get("@type") == "Organization" and "starkware" in json.dumps(g).lower() for g in nodes): bad.append(f"{path}: StarkWare Organization")
    if path != "index.html" and 'href="/method/"' not in text: bad.append(f"{path}: no link to /method/")
    if path not in ("index.html", "404.html"):
        wp = next((g for g in nodes if g.get("@type") == "WebPage"), None)
        upd = re.search(r'<p class="checked">Last updated <time datetime="([^"]+)">', text)
        if not upd: bad.append(f"{path}: no visible Last updated")
        elif not wp or wp.get("dateModified") != upd.group(1): bad.append(f"{path}: dateModified differs from Last updated")
    if exists:
        for h_ in m.hrefs:
            if h_.startswith("/"):
                pth = h_.split("#")[0]
                if not exists(pth): bad.append(f"{path}: broken link {h_}")
                if re.fullmatch(r"/(%s)" % DIRS, pth): bad.append(f"{path}: link without slash {h_}")
        og = (m.metas.get("og:image") or "").replace(SITE + "/", "")
        if not exists("/" + og): bad.append(f"{path}: og:image missing {og}")
    return bad


def check(site, R, I, exists, og_size=None):
    """site: the dict build() returned. exists(href) -> bool. og_size(png) -> (w, h, bytes). Returns a list of problems."""
    files, qa = site["files"], site["qa"]
    bad = []
    hub_slugs = {h["path"].split("/")[1] for h in HUBS.values()} | {NOPLAN.split("/")[1]}
    for c in I["items"]:
        if c["id"] in hub_slugs: bad.append(f"company id {c['id']} collides with a hub page")
        for k in c.get("category") or []:
            if k not in CATS: bad.append(f"{c['id']}: unknown category {k}")
        if not c.get("category"): bad.append(f"{c['id']}: no category")
    for path, text in files.items():
        if path.endswith(".md"):
            if "\u2014" in text or "\u2013" in text: bad.append(f"{path}: dash")
            if RELATIVE.search("\n".join(text.splitlines()[:3])): bad.append(f"{path}: relative time in first lines")
            continue
        bad += check_page(path, text, exists)
        d = path[:-len("/index.html")]
        if re.fullmatch(r"(chains|companies|compare)/[^/]+", d) and d + ".md" not in files: bad.append(f"{path}: no .md copy")
    # about: every sameAs is one of that row's own source links, never a starkware domain
    for c, kind in [(c, "chains") for c in R["chains"]] + [(c, "companies") for c in site["paged"]]:
        p = f"{kind}/{c['id']}/index.html"
        m = Meta(); m.feed(files.get(p, ""))
        node = next((g for g in graph_nodes(m) if g.get("@id", "").endswith("#chain" if kind == "chains" else "#company")), None)
        if not node: bad.append(f"{p}: no about entity"); continue
        wp = next((g for g in graph_nodes(m) if g.get("@type") == "WebPage"), {})
        if wp.get("about", {}).get("@id") != node["@id"]: bad.append(f"{p}: WebPage about does not point to the entity")
        for u in node.get("sameAs", []):
            hosts = [host_of(l["url"]) for l in c["links"]]
            if not re.fullmatch(r"https://[^/]+/", u) or "starkware" in u or not any(h == host_of(u) or h.endswith("." + host_of(u)) for h in hosts):
                bad.append(f"{p}: sameAs {u} is not the homepage of one of its own source domains")
        if kind == "chains" and "What the status means" not in files[p]: bad.append(f"{p}: no status explainer")
    meth = files.get("method/index.html", "")
    for x in site.get("changes", []):
        if H.escape(x["text"]) not in meth and x["text"] not in meth: bad.append(f"method: change {x['date']} missing")
    if "404.html" not in files: bad.append("no 404.html")
    for png in site["og"]:
        if not exists("/" + png): bad.append(f"og image missing {png}"); continue
        if og_size:
            w, h_, n = og_size(png)
            if (w, h_) != (1200, 630): bad.append(f"{png}: {w}x{h_}, expected 1200x630")
            if n > 80_000: bad.append(f"{png}: {n // 1000} KB, over 80 KB")
    vis = lambda p: visible(files.get(p, ""))
    for c in R["chains"]:
        p = f"chains/{c['id']}/index.html"
        if p not in files: bad.append("missing page " + p); continue
        if c["name"] not in vis(p): bad.append(f"{p}: name missing")
        for l in c["links"]:
            if l["url"] not in files[p] and H.escape(l["url"]) not in files[p]: bad.append(f"{p}: source missing {l['url']}")
    for c in I["items"]:
        p = f"companies/{c['id']}/index.html" if c["status"] != "no_public_plan" else f"{NOPLAN}/index.html"
        if p not in files: bad.append("missing page " + p); continue
        if c["name"] not in vis(p): bad.append(f"{p}: {c['name']} missing")
        if not any(l["url"] in files[p] or H.escape(l["url"]) in files[p] for l in c["links"]): bad.append(f"{p}: no source for {c['name']}")
        if c["status"] == "no_public_plan" and f'id="{c["id"]}"' not in files[p]: bad.append(f"{p}: no anchor for {c['id']}")
        for k in c["category"]:
            if k in HUBS:
                hp = HUBS[k]["path"] + "/index.html"
                if co_href(c) not in files.get(hp, ""): bad.append(f"{hp}: no link to {c['name']}")
    for a, b in PAIRS:
        p = f"compare/{a}-vs-{b}/index.html"
        if p not in files: bad.append("missing page " + p); continue
        for x in (a, b):
            c = next(c for c in R["chains"] if c["id"] == x)
            if c["name"] not in vis(p): bad.append(f"{p}: {c['name']} missing")
            if not all(l["url"] in files[p] or H.escape(l["url"]) in files[p] for l in c["links"]): bad.append(f"{p}: sources of {c['name']} missing")
    inf = files.get("infrastructure/index.html", "")
    for c in I["items"]:
        if c["name"] not in visible(inf): bad.append(f"infrastructure: missing {c['name']}")
        if not any(l["url"] in inf or H.escape(l["url"]) in inf for l in c["links"]): bad.append(f"infrastructure: no source for {c['name']}")
        if co_href(c) not in inf: bad.append(f"infrastructure: row {c['name']} has no link to {co_href(c)}")
    faq = files.get("faq/index.html", "")
    m = Meta(); m.feed(faq)
    ld = next((g for g in graph_nodes(m) if g.get("@type") == "FAQPage"), None)
    vis_ = [H.unescape(re.sub(r"<[^>]+>", "", a)) for _, a in qa]
    if not ld or [q["acceptedAnswer"]["text"] for q in ld["mainEntity"]] != vis_: bad.append("faq: FAQPage text differs from visible answers")
    for q_, a_ in qa:
        if RELATIVE.search(q_ + " " + a_): bad.append(f"faq: relative time in '{q_}'")
    return bad
