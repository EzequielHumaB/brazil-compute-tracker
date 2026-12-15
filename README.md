# Brazil Compute Tracker

A dashboard that tracks AI and cloud compute in Brazil, and what it takes legally to build a data center there.

Research current as of **9 December 2026**. Costs are in US dollars, converted at about R$5.2 per US$1.

> **Not legal advice.** The compliance data summarises laws, regulations and pending decisions from public sources. Some come from law-firm and press summaries because the official legislation site (planalto.gov.br) blocks automated access. Check the primary source before relying on any item.

## What's in it

**Market**: what compute exists
- Headline figures on capacity and investment
- Brazil's supercomputers (log-scale chart)
- The São Paulo data center pipeline
- GPU cloud availability in Brazil
- Major announced investments and a timeline

**Compliance**: what it takes to build a data center
- 29 requirements across 8 stages: site and land, environment, water, power, building, telecom, tax and finance, and data and operations. Each one lists the authority, legal basis, status, risk level and source.
- A project profile (foreign-backed? rural land? needs transmission? using Redata? …) that filters the list to the rules that apply.
- A watchlist of 11 pending decrees, court cases and bills.

Key laws covered include Lei 15.504/2026 (Redata), Lei 15.190/2025 and Lei 15.300/2025 (environmental licensing), Decreto 12.772/2025 (PNAST grid access), Lei 5.709/1971 with STF ADPF 342 / ACO 2.463 (foreign ownership of rural land), Lei 9.433/1997 (water), Anatel Res. 780/2025 and 715/2019, and the LGPD.

## Files

| Path | What it is |
|---|---|
| `index.html` | The dashboard page |
| `data/market/*.json` | Market datasets |
| `data/compliance/compliance_reqs.json` | The 29 requirements |
| `data/compliance/compliance_watch.json` | The watchlist |
| `scripts/build.py` | Builds the original compliance JSON |
| `scripts/refresh_2026_12_09.py` | Applies the 9 Dec 2026 research refresh |
| `routine/routine_prompt.txt` | Instructions for the weekly automated check |

## Running it

The page is built for the claude.ai dashboard runtime: it reads its data through a `dash` object provided there and loads d3 v7. Opened on its own (or on GitHub Pages) it will not show data. The JSON files are plain data and can be used directly.

The scripts in `scripts/` read and write the compliance JSON in the current folder, so run them from `data/compliance/`.

## Keeping it current

A scheduled job re-checks the watchlist and the high-risk or unsettled requirements every Monday. Rows it changes get a new `changed` date and a `change_note`. The rules it follows are in `routine/routine_prompt.txt`.
