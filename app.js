(() => {
  const R = window.READINESS, I = window.INFRA;
  const START = Date.UTC(2026, 0, 1), END = Date.UTC(2030, 0, 1);
  const YEARS = [2026, 2027, 2028, 2029];
  const LABEL = { live: "Signing live", in_progress: "In progress", planned: "Planned", research: "Research", no_public_plan: "No plan found", not_established: "Not established" };
  const pct = t => (t - START) / (END - START) * 100;
  const ms = iso => Date.parse(iso + "T00:00:00Z");
  const day = iso => /^\d{4}-\d\d-\d\d$/.test(iso || "")
    ? new Date(ms(iso)).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }) : iso;

  function el(tag, cls, ...kids) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    n.append(...kids.filter(k => k != null && k !== ""));
    return n;
  }
  // Chains show the date everything is post-quantum, not only user signatures. Services have one date.
  const when = c => c.control
    ? { kind: c.headlineKind, end: c.sortDate, precision: c.datePrecision, label: c.dateLabel }
    : { kind: c.fullKind, end: c.fullDate, precision: c.fullPrecision, label: c.fullLabel };
  // Same rule for every row: live already, or an official target by the end of March 2027
  const byMarch = w => w.kind === "live" || (w.kind === "target" && w.end <= "2027-03-31");
  const tone = w => byMarch(w) ? "yes" : w.label === "Not established" ? "unknown" : "no";
  const label = (c, s) => (c.control && s === "live" ? "Live" : LABEL[s]) || s;   // "Signing live" is only true of chains
  const status = (c, s = c.status) => el("span", "st " + s, label(c, s));
  const date = c => {
    const w = when(c);
    if (w.kind !== "live") return w.label;
    return w.end ? "Since " + w.label : c.control && c.status !== "live" ? "Partly live" : "Live";
  };

  function years(title) {
    const d = el("div", "years mono", title ? el("b", "", title) : null);
    YEARS.forEach(y => { const s = el("span", "", String(y)); s.style.left = pct(Date.UTC(y, 0, 1)) + "%"; s.setAttribute("aria-hidden", "true"); d.append(s); });
    return d;
  }

  // The end date is the last day of the period the source names, so the bar runs back from it.
  function track(c, checked, w = when(c), text = date(c), extra = "") {
    const t = el("div", "track " + tone(w) + extra);
    YEARS.forEach(y => { const g = el("i"); g.style.left = pct(Date.UTC(y, 0, 1)) + "%"; t.append(g); });
    const now = pct(ms(checked)), today = el("i", "now");
    today.style.left = now + "%";
    t.append(today);

    const label = el("span", "", text), mark = el("b");
    if (w.kind === "none") { label.className = "none"; label.style.left = `calc(${now}% + 8px)`; t.append(label); return t; }

    let from, to;
    if (w.kind === "live") {
      mark.className = "solid";
      to = now; from = w.end ? pct(ms(w.end)) : now;
      if (from < 0) { from = 0; mark.classList.add("earlier"); }   // started before the axis
    } else {
      const end = new Date(ms(w.end) + 864e5), start = new Date(end);
      const months = { month: 1, quarter: 3, half_year: 6, year: 12 }[w.precision] || 0;
      start.setUTCMonth(start.getUTCMonth() - months);
      from = pct(+start); to = pct(+end);
      if (from >= 100) {           // past the end of the axis
        label.textContent = w.label + " →";
        label.style.right = "0";
        t.append(label); return t;
      }
    }
    if (to - from < .5) { mark.classList.add("dot"); mark.style.left = to + "%"; }
    else { mark.style.left = from + "%"; mark.style.width = (to - from) + "%"; }
    if (to > 60) {
      label.style.right = `calc(${100 - from}% + 4px)`;
      label.style.textAlign = "right";
      if (from > now) label.style.maxWidth = `calc(${from - now}% - 8px)`;   // stay clear of the today line
    }
    else label.style.left = `calc(${to}% + 10px)`;
    t.append(mark, label);
    if (c.milestone && !extra) {   // an earlier step before the full date, e.g. Ethereum's end of 2027 upgrade
      const x = pct(ms(c.milestone.date) + 864e5), m = el("b", "dot"), l = el("span", "ms", c.milestone.label);
      m.style.left = x + "%";
      l.style.right = `calc(${100 - x}% + 8px)`; l.style.textAlign = "right";
      l.style.maxWidth = `calc(${x - now}% - 10px)`;
      t.append(m, l);
    }
    return t;
  }

  // Assets can move before the protocol does (smart contract wallets on EVM chains, PQSB on Bitcoin once audited),
  // so each chain gets a second, thinner lane for its assets under the protocol lane
  function assetTrack(c, checked) {
    const a = c.assets || { kind: "none", label: "No separate date" };
    const w = { kind: a.kind, end: a.date, precision: a.precision, label: a.label };
    return track(c, checked, w, a.label, " asset");
  }
  const lanes = (c, checked) => el("div", "lanes", track(c, checked), assetTrack(c, checked));

  const sentence = t => t[0] + t.slice(1).toLowerCase();   // ONE COMPANY becomes One company

  // Every row has its own page (companies with no public plan share one); a small link sits under the sources
  function page(c) {
    const none = c.control && c.status === "no_public_plan";
    const a = el("a", "more", none ? "All companies with no public plan \u2192" : "Is " + c.name + " quantum safe? \u2192");
    a.href = c.control ? (none ? "/companies/no-public-plan/#" + c.id : "/companies/" + c.id + "/") : "/chains/" + c.id + "/";
    return a;
  }

  // Opened row: what runs now, what is next, and one or two sources
  function detail(c) {
    const links = el("p", "links", ...c.links.map(l => {
      const a = el("a", "", l.title);
      a.href = l.url; a.rel = "noopener";
      return a;
    }));
    return el("div", "detail" + (c.control ? " four" : ""),
      el("div", "", el("h3", "mono sub", c.control ? "Now" : "Latest"), el("p", "", c.now)),
      c.next ? el("div", "", el("h3", "mono sub", "Next"), el("p", "", c.next)) : null,
      c.missing ? el("div", "", el("h3", "mono sub", "Protocol"), el("p", "", c.missing)) : null,
      c.assets ? el("div", "", el("h3", "mono sub", "Assets"), el("p", "", c.assets.text)) : null,
      c.control ? el("div", "", el("h3", "mono sub", "Who can stop it"), el("p", "", sentence(c.control))) : null,
      el("div", "", el("h3", "mono sub", c.links.length > 1 ? "Sources" : "Source"), links, page(c)));
  }

  // The first seven are in an order we chose. The rest follow by full date. R.orderRule says so on the page.
  const FIRST = ["starknet", "ethereum", "bitcoin", "zcash", "solana", "miden", "near"];
  const rank = c => { const i = FIRST.indexOf(c.id); return i < 0 ? FIRST.length : i; };
  const KIND = { live: 0, target: 1, none: 2 };
  const order = (a, b) => rank(a) - rank(b) || KIND[a.fullKind] - KIND[b.fullKind]
    || (a.fullDate || "9999").localeCompare(b.fullDate || "9999")
    || a.name.localeCompare(b.name);

  function tag(c) {
    return c.scheme ? el("span", "tag mono " + c.scheme.type, c.scheme.label) : null;
  }
  function line(c) {
    const i = c.accent ? c.headline.indexOf(c.accent) : -1;
    if (i < 0) return el("div", "line", c.headline);
    return el("div", "line", c.headline.slice(0, i), el("span", "soon", c.accent), c.headline.slice(i + c.accent.length));
  }
  function logo(c) {
    const i = el("img", "logo");
    i.alt = ""; i.width = i.height = 32; i.loading = "lazy"; i.src = "assets/logos/" + c.id + ".png";
    return i;
  }
  function row(c, checked) {
    const sum = el("summary", "row-grid",
      el("div", "who", logo(c), el("div", "", el("div", "name", el("span", "", c.name), el("span", "meta", tag(c))), line(c))),
      c.control ? track(c, checked) : lanes(c, checked), status(c));
    const d = el("details", "chain", sum, detail(c));
    d.id = (c.control ? "infra-" : "") + c.id;
    return d;
  }

  // The two lists
  const group = c => c.status === "live" ? 0 : c.sortDate ? 1 : 2;
  // Crypto companies come first, led by seven we chose
  const TOP = ["binance", "bitgo", "bybit", "chainlink", "circle", "coinbase", "eigenlayer"];
  const CRYPTO = new Set([...TOP, ..."kraken okx upbit fireblocks anchorage safe turnkey metamask ledger trezor phantom trust-wallet ready tether layerzero wormhole infura alchemy quicknode lido succinct risc-zero espresso openzeppelin".split(" ")]);
  const place = c => { const i = TOP.indexOf(c.id); return i >= 0 ? i : CRYPTO.has(c.id) ? TOP.length : TOP.length + 1; };
  const byGroup = (a, b) => place(a) - place(b) || group(a) - group(b) || a.name.localeCompare(b.name);
  const lists = {
    chains: { rows: [...R.chains].sort(order), checked: R.checked, rules: R.statusRules, order: R.orderRule, dates: "Protocol, and below it assets", green: "live now", red: "later than March 2027, or no date", title: "When does each chain go post-AI/post-quantum?" },
    infrastructure: I && { rows: [...I.items].sort(byGroup), checked: I.checked, title: "When does infrastructure go post-AI/post-quantum?",
      rules: { live: "customers can use it now", in_progress: "beta, test network or partly live", planned: "announced", research: "being studied", no_public_plan: "none on its site or X" },
      green: "live", red: "later, or no official date", order: "Crypto companies first, starting with seven I chose. The rest go live first, then dated, then no date." }
  };
  for (const [id, list] of Object.entries(lists)) {
    if (!list) continue;
    const panel = document.getElementById(id), at = q => panel.querySelector(q);
    at(".years").replaceWith(years(list.dates));
    at(".rows").replaceChildren(...list.rows.map(c => row(c, list.checked)));
    at(".order").textContent = list.order;
    at(".rules").replaceChildren(...Object.entries(list.rules).filter(([k]) => list.rows.some(c => c.status === k))
      .map(([k, v]) => el("span", "", status(list.rows[0], k), " " + v)),
      el("span", "", el("span", "key yes", "Green date"), " " + list.green + ", or officially targeted by the end of March 2027"),
      el("span", "", el("span", "key no", "Red date"), " " + list.red),
      list.rows.some(c => tone(when(c)) === "unknown") ? el("span", "", el("span", "key", "Grey date"), " not established from the sources I checked") : "");
  }
  // Key facts under the hero, one sentence each. tools/pages.py key_facts() writes the same sentences and the prerender checks they match.
  const and = xs => xs.length < 2 ? xs.join("") : xs.slice(0, -1).join(", ") + " and " + xs[xs.length - 1];
  const inl = l => (/^(By|End of|No later than) /.test(l) ? l[0].toLowerCase() + l.slice(1) : l).replace(/\s*\(([^()]*)\)$/, ", $1");
  const longDay = iso => new Date(ms(iso)).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
  const byName = (a, b) => a.name.toLowerCase() < b.name.toLowerCase() ? -1 : a.name.toLowerCase() > b.name.toLowerCase() ? 1 : 0;
  function keyFacts() {
    const n = R.chains.length, m = I.items.length, names = xs => and(xs.map(c => c.name));
    const sign = R.chains.filter(c => c.status === "live").sort(byName);
    const full = R.chains.filter(c => c.fullKind === "live").sort(byName);
    const dated = R.chains.filter(c => c.fullKind === "target").sort((a, b) => a.fullDate.localeCompare(b.fullDate) || byName(a, b));
    const first = dated.filter(c => c.fullDate === dated[0]?.fullDate);
    const none = R.chains.filter(c => c.fullKind === "none").sort(byName);
    const ilive = I.items.filter(c => c.status === "live"), noplan = I.items.filter(c => c.status === "no_public_plan");
    const ex = I.items.filter(c => c.category.includes("exchange")), exlive = ex.filter(c => c.status === "live").sort(byName);
    return [
      sign.length ? `${sign.length} of the ${n} chains tracked have post-quantum signing live for users on mainnet: ${names(sign)}.` : `None of the ${n} chains tracked has post-quantum signing live for users on mainnet.`,
      full.length ? `${full.length} of the ${n} chains tracked are fully post-quantum: ${names(full)}.` : `None of the ${n} chains tracked is fully post-quantum yet.`,
      `${dated.length} chains have a published date for being fully post-quantum, in date order: ${names(dated)}.`,
      first.length ? `The first expected to be fully post-quantum ${first.length > 1 ? "are" : "is"} ${and(first.map(c => `${c.name} (${inl(c.fullLabel)})`))}.` : "",
      `${none.length} chains have no published date for being fully post-quantum: ${names(none)}.`,
      `${ilive.length} of the ${m} infrastructure companies tracked have post-quantum cryptography live for customers, and ${noplan.length} have no public plan.`,
      exlive.length ? `${exlive.length} of the ${ex.length} crypto exchanges tracked have post-quantum cryptography live for customers: ${names(exlive)}.` : `None of the ${ex.length} crypto exchanges tracked has post-quantum cryptography live for customers.`,
      `Last updated ${longDay(R.checked > I.checked ? R.checked : I.checked)}.`,
    ].filter(Boolean);
  }
  const facts = document.querySelector("#keyfacts ul");
  if (facts && I) facts.replaceChildren(...keyFacts().map(t => el("li", "", t)));

  document.getElementById("count").textContent = R.chains.length + " chains";
  document.querySelector(".corners .checked").textContent = "Checked " + day(R.checked);

  // Tabs. #infrastructure in the address opens the second one
  const tabs = [...document.querySelectorAll("[role=tab]")];
  let open;
  function show(id) {
    open = id;
    tabs.forEach(t => {
      const on = t.getAttribute("aria-controls") === id;
      t.setAttribute("aria-selected", on);
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
    document.querySelector("footer .checked").textContent = "Checked " + day(lists[id].checked);
  }
  function pick(t) {
    show(t.getAttribute("aria-controls"));
    history.replaceState(null, "", open === "chains" ? location.pathname + location.search : "#" + open);
  }
  tabs.forEach((t, i) => {
    t.addEventListener("click", () => pick(t));
    t.addEventListener("keydown", e => {
      const to = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[e.key];
      if (to === undefined) return;
      e.preventDefault();
      const next = tabs[(to + tabs.length) % tabs.length];
      next.focus(); pick(next);
    });
  });
  function fromAddress() {
    const id = location.hash.slice(1);
    if (!lists[id]) return;
    show(id);
    document.getElementById("list").scrollIntoView();
  }
  show("chains");
  if (I) { document.querySelector(".tabs").hidden = false; fromAddress(); addEventListener("hashchange", fromAddress); }

  // copy.md: the open list as Markdown, with sources
  const md = (id = open) => ["# " + lists[id].title, "",
    ...lists[id].rows.map(c => `- **${c.name}**: ${c.headline}. ${c.control ? "Date" : "Fully post-quantum"}: ${date(c)}. ${c.control ? "Status" : "User signatures"}: ${label(c, c.status)}. ${c.control ? `Covers: ${sentence(c.protects)}. ` : ""}${c.control ? "Now" : "Latest"}: ${c.now} ${c.next ? `Next: ${c.next}${c.next.endsWith(".") ? "" : "."} ` : ""}${c.missing ? `Full security: ${c.missing} ` : ""}${c.assets ? `Assets: ${c.assets.label}. ${c.assets.text} ` : ""}${c.control ? `Who can stop it: ${sentence(c.control)}. ` : ""}${c.links.map(l => l.url).join(" , ")}`), "",
    ...(id === "infrastructure" ? ["My view: " + document.querySelector(".view p").textContent, ""] : []),
    document.querySelector("footer .made").textContent, "Checked " + day(lists[id].checked) + "."].join("\n");
  window.PQ = { md, day };   // used by tools/prerender.py to write the Markdown and JSON copies
  const copy = document.querySelector(".copy"), word = copy.querySelector("span");
  copy.addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(md()); word.textContent = "copied"; }
    catch { word.textContent = "copy failed"; }
    setTimeout(() => { word.textContent = "copy.md"; }, 1600);
  });

  // Keep the floating button off the list
  new IntersectionObserver(([e]) => copy.classList.toggle("away", e.isIntersecting), { rootMargin: "0px 0px -60px" })
    .observe(document.getElementById("list"));
})();
