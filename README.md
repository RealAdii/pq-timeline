# Post-quantum readiness tracker

When does each blockchain, and the infrastructure around it, go post-quantum? This tracks 18 chains and 53 companies (exchanges, custodians, wallets, banks and big tech): what each has live today against quantum attacks, the official target date for the rest, and a source for every row.

**Live: https://pqailivestatus.com**

A personal project by Adithya ([@adiihq](https://x.com/adiihq)), inspired by posts from [Josh Stark](https://x.com/0xstark/status/2128858614626766960) and [binji](https://x.com/binji_x/status/2128872332823257295). Spotted a mistake? DM me on X or open an issue.

## The data

| Format | URL |
| --- | --- |
| Web page | https://pqailivestatus.com |
| One page per chain | https://pqailivestatus.com/chains/bitcoin/ (and so on) |
| Infrastructure | https://pqailivestatus.com/infrastructure/ |
| FAQ | https://pqailivestatus.com/faq/ |
| Markdown | https://pqailivestatus.com/index.md |
| JSON | https://pqailivestatus.com/data.json |
| For LLMs | https://pqailivestatus.com/llms.txt |

In this repo: `data.js` (chains) and `infra.js` (companies) hold the data. Every other page is generated from them.

Chains tracked: Starknet, Ethereum, Bitcoin, Zcash, Solana, NEAR, Tempo, Stacks, XRP Ledger, Zama, Avalanche, Bittensor, BNB Chain, Cardano, Celestia, Hyperliquid, Polygon, Sui.

## Running it

Plain HTML, CSS and JS, no build step. Serve the folder with any static server, for example `python3 -m http.server`.

After editing `data.js` or `infra.js`, run `python3 tools/prerender.py`. It writes every row into the HTML (so agents and crawlers that don't run JavaScript can read it), regenerates the chain pages, FAQ, Markdown, JSON, llms.txt and sitemap, and checks the output. It needs Google Chrome and agent-browser. `python3 tools/prerender.py --check https://pqailivestatus.com/` runs the same checks on the live site.

Agents that send `Accept: text/markdown` get Markdown instead of HTML at `/` and at each chain page.

## License

Code: MIT. Data: CC BY 4.0, please link back to https://pqailivestatus.com when you use it.
