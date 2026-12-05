# pq-timeline

When does each chain, and the infrastructure around it, go post-quantum? A personal project by Adithya, based on posts by Josh Stark and binji.

Live: https://pq-timeline.vercel.app (soon https://pqailivestatus.com)

Plain HTML, CSS and JS, no build step. Chain data is in `data.js`, infrastructure in `infra.js`. Open `index.html` through any static server, for example `python3 -m http.server`.

## For agents
Every row is in the HTML, so agents that don't run JavaScript can read it. There are also plain copies: `/index.md` (Markdown, also served at `/` to requests with `Accept: text/markdown`), `/llms.txt`, `/llms-full.txt` and `/data.json`.

After editing `data.js` or `infra.js`, run `python3 tools/prerender.py` to rebuild them (needs Google Chrome and agent-browser).
