# TrackQuant & PropMonte — Open Sports & Racing Probability Calibration Benchmarks + Remote MCP / OpenAPI Hub

[![Independent Research](https://img.shields.io/badge/type-Independent%20Sports%20Statistics%20SaaS-0f172a)]()
[![Zero Bookmaker Links](https://img.shields.io/badge/affiliates-Zero%20Bookmaker%20Links-15803d)]()
[![MCP & OpenAPI 3.1](https://img.shields.io/badge/interface-HTTP%20MCP%20%2B%20OpenAPI%203.1%20%2B%20RSS-0284c7)]()

Public out-of-sample (OOS) calibration summaries, machine-readable endpoints (`OpenAPI 3.1`, remote `HTTP MCP`, `llms.txt`, `RSS 2.0`), and reproducible verification scripts covering **6 independent quantitative sports & horse racing research portals** across Australia, Japan, France, UK & Ireland, Hong Kong, and US NBA/MLB.

> **Strict Positioning**: Every portal listed here is an **independent historical sports data & statistical research software tool**. None of these sites accept wagers, operate as bookmakers/sportsbooks, include bookmaker affiliate links, or promise financial returns. Good days and bad days are archived transparently.

---

## 1. Live Multi-Market Portal Matrix & Verified OOS Benchmarks

| Market | Live Portal | Historical Corpus | Recent Verified Out-of-Sample Benchmark | Open Machine-Readable Feeds |
| :--- | :--- | :--- | :--- | :--- |
| **🇦🇺 Australia Racing** | [au.trackquant.win](https://au.trackquant.win/) | `33,470` races (`324,026` runners) | `142` OOS races (`2026-12-26..27`): `#1 Win 41.5%` (vs Fav `39.4%`) · `Top-3 Cov 73.2%` | [RSS](https://au.trackquant.win/rss.xml) · [llms.txt](https://au.trackquant.win/llms.txt) · [AI/MCP](https://au.trackquant.win/ai) |
| **🇯🇵 Japan Racing (JRA & NAR)** | [jp.trackquant.win](https://jp.trackquant.win/) | `3,726` races (`51,577` runners) | `84` OOS races (`2026-12-20..27` JRA Year-End G1): `#1 Win 35.7%` · `Top-3 Cov 60.7%` | [RSS](https://jp.trackquant.win/rss.xml) · [llms.txt](https://jp.trackquant.win/llms.txt) · [AI/MCP](https://jp.trackquant.win/ai) |
| **🇫🇷 France Racing (PMU Galop & Trot)** | [fr.trackquant.win](https://fr.trackquant.win/) | `1,036` races (`11,922` runners) | `76` OOS races (`2026-12-17..23` PLAT): `#1 Win 23.7%` (vs Fav `22.4%`) · `Top-3 Cov 53.9%` | [RSS](https://fr.trackquant.win/rss.xml) · [llms.txt](https://fr.trackquant.win/llms.txt) · [Quinté+](https://fr.trackquant.win/quinte) |
| **🇬🇧🇮🇪 UK & Ireland Racing** | [trackquant.co.uk](https://trackquant.co.uk/) | `10,073+` races · Free 60-day CSV (`2,013` races / `19,104` runners) | `2,013` OOS races: Odds-Free LL `1.84664` · `#1 Win 32.44%` · Expected/Actual Wins `2,013.0 / 2,014` | [60d CSV](https://trackquant.co.uk/samples/uk_60d_oos_sample.csv) · [Developers](https://trackquant.co.uk/developers) · [RSS](https://trackquant.co.uk/rss.xml) · [llms.txt](https://trackquant.co.uk/llms.txt) |
| **🇭🇰 Hong Kong Racing** | [trackdatahk.com](https://trackdatahk.com/) | `10.3` seasons (`8,667` races / `105,810` runner records) | Pre-race SHA-256 archived cards, 3 independent rating axes (sectional speed, jockey/trainer & barrier draw, pace), free 10-season fast lookup (`/senior`, `/ask`) | [Fast Lookup](https://trackdatahk.com/senior) · [Proof](https://trackdatahk.com/proof) · [RSS](https://trackdatahk.com/rss.xml) · [llms.txt](https://trackdatahk.com/llms.txt) |
| **🇺🇸 US NBA & MLB Simulation** | [propmonte.com](https://propmonte.com/) | 10,000-draw conditional player distributions & 2–6 pick same-game correlation | Pre-tip SHA-256 NBA Scorecard (`2026-12-27`): `65.2%` (`107/164`) on `>=58%` high-conviction calls (`219` graded, `16` DNP voids) | [NBA Board](https://propmonte.com/nba) · [2-6 Sim](https://propmonte.com/nba/tools/parlay-simulator) · [Recap](https://propmonte.com/nba/recap) · [RSS](https://propmonte.com/rss.xml) · [llms.txt](https://propmonte.com/llms.txt) |

- **Global Hub & Aggregated Index**: [https://trackquant.win/](https://trackquant.win/) ([Global RSS](https://trackquant.win/rss.xml) · [Global llms.txt](https://trackquant.win/llms.txt) · [Benchmarks JSON](https://trackquant.win/api/v1/benchmarks))
- **Dedicated UK 60-Day OOS CSV Repository**: [lrw98/uk-racing-oos-calibration-sample](https://github.com/lrw98/uk-racing-oos-calibration-sample)

---

## 2. 15-Second Live Verification (Zero Dependencies)

Run the included Python 3 standard-library script to pull live benchmark JSON, check `llms.txt` / `rss.xml` endpoints across all 6 portals, and inspect zero-margin Fair Odds (`1 / p`):

```bash
python3 verify_live_benchmarks.py
```

Or query the live Global Benchmarks JSON directly:

```bash
curl -sS https://trackquant.win/api/v1/benchmarks | python3 -m json.tool
```

---

## 3. Connect AI Agents via Remote HTTP MCP or OpenAPI 3.1

TrackQuant exposes an official **OpenAPI 3.1** schema and a **Remote HTTP JSON-RPC 2.0 MCP Server** with `$0` free starter keys (`300 credits/month`, unlocking Races 1–2, Race 3 member bonus, venue draw bias, and settled OOS history):

- **OpenAPI 3.1 Spec**: `https://trackquant.win/api/v1/openapi.json`
- **Remote HTTP MCP Endpoint**: `POST https://trackquant.win/api/mcp`
- **Free $0 Starter API Key & Guides**:
  - Claude Connectors & Remote MCP: [https://trackquant.win/ai/claude](https://trackquant.win/ai/claude)
  - ChatGPT Custom GPT Actions: [https://trackquant.win/ai/chatgpt](https://trackquant.win/ai/chatgpt)
  - Google Gemini Function Calling: [https://trackquant.win/ai/gemini](https://trackquant.win/ai/gemini)
  - DeepSeek Tool Calling: [https://trackquant.win/ai/deepseek](https://trackquant.win/ai/deepseek)
  - X Grok Audit Prompts: [https://trackquant.win/ai/grok](https://trackquant.win/ai/grok)

See [`mcp-config.example.json`](./mcp-config.example.json) for a copy-paste MCP client configuration.

---

## 4. Free Interactive Research Tools (No Login Required)

- **Hong Kong 10-Season Big-Text Fast Q&A**: [https://trackdatahk.com/senior](https://trackdatahk.com/senior)
- **UK & Ireland 90+ Racecourse Empirical Draw & Going Tables**: [https://trackquant.co.uk/courses](https://trackquant.co.uk/courses)
- **NBA & MLB 2–6 Pick Same-Game Correlation Simulator**: [https://propmonte.com/nba/tools/parlay-simulator](https://propmonte.com/nba/tools/parlay-simulator)
- **60-Second Blind Fair-Odds Calibration Challenge**: [AU](https://au.trackquant.win/challenge) · [JP](https://jp.trackquant.win/challenge) · [FR](https://fr.trackquant.win/challenge)
- **SHA-256 Pre-Race Cryptographic Proof Ledgers**: [HK](https://trackdatahk.com/proof) · [UK](https://trackquant.co.uk/proof) · [AU](https://au.trackquant.win/proof) · [JP](https://jp.trackquant.win/proof) · [FR](https://fr.trackquant.win/proof)

---

## 5. Statutory Disclosures & Non-Affiliation

All portals are independent sports historical data and statistical analytics software only — zero wagers accepted, zero bookmaker affiliate links, zero affiliation with HKJC, BHA, HRI, Racing Australia, TAB, JRA, NAR, France Galop, LeTROT, PMU, NBA, MLB, NBPA, or MLBPA.

- **Hong Kong (`18+`)**: Independent statistical research tool; not affiliated with HKJC. Ping Wo Fund Helpline: **`1834 633`**.
- **UK & Ireland (`18+`)**: UK BeGambleAware / GamCare: **`0808 8020 133`** | Ireland GamblingCare.ie: **`1800 936 725`**.
- **Australia (`18+`)**: Non-wagering statistical analytics SaaS. Gambling Help Online: **`1800 858 858`** (`gamblinghelponline.org.au`).
- **Japan (`20歳以上` — 競馬法第28条)**: 20歳未満の勝馬投票券購入は法律で禁止。JRA/NAR 非提携の独立統計分析。相談窓口：**`0570-064-556`**.
- **France (`18+`, Interdit aux mineurs -18 ans)**: Analyse statistique indépendante, sans affiliation avec France Galop / LeTROT / PMU. Joueurs Info Service : **`09 74 75 13 13`** (appel non surtaxé).
- **United States (`18+` / `21+` in select states)**: Independent statistical & fantasy research software only. Problem Gambling Helpline: **`1-800-GAMBLER`** (NCPG).

## Companion Open Data Repositories

- 🇬🇧 **UK & Ireland 60-Day OOS Calibration Sample (`v1.0.0`, 2,013 Races / 19,104 Runners)**: [lrw98/uk-racing-oos-calibration-sample](https://github.com/lrw98/uk-racing-oos-calibration-sample) → Live API & CSV docs: [trackquant.co.uk/developers](https://trackquant.co.uk/developers)
- 🇭🇰 **Hong Kong 10-Season Sha Tin & Happy Valley Track/Draw/Pace Open CSV**: [lrw98/hk-racing-10season-track-draw-bias](https://github.com/lrw98/hk-racing-10season-track-draw-bias) → Live bilingual directory: [trackdatahk.com/stats](https://trackdatahk.com/stats) · [Active Horses](https://trackdatahk.com/stats/horses) · [Top Jockeys](https://trackdatahk.com/stats/jockeys)
- 🇺🇸 **PropMonte NBA & MLB 10,000-Draw Monte Carlo Benchmarks**: [lrw98/propmonte-nba-mlb-simulation-benchmarks](https://github.com/lrw98/propmonte-nba-mlb-simulation-benchmarks) → Live Terminal: [propmonte.com](https://propmonte.com)

## Official MCP Registry & Technical Publications

- **Official MCP Registry**: [`io.github.lrw98/trackquant-racing-mcp`](https://registry.modelcontextprotocol.io/v0/servers?search=trackquant) — Remote Streamable HTTP endpoint `https://trackquant.win/api/mcp` (`get_oos_benchmarks` keyless, 0 credits) · [Setup Docs](https://trackquant.win/ai/mcp) · [OpenAPI 3.1](https://trackquant.win/api/v1/openapi.json)
- **TensorBlock MCP Directory**: [TrackQuant MCP Profile](https://tensorblock.co/mcp/servers/trackquant-win-ai-mcp-bc82dd6b)
- **Technical Write-up (Dev.to)**: [Why 90% of Sports Betting Models Fail Out-of-Sample: Lessons from 150,000+ Calibrated Horse Races](https://dev.to/trackquant/why-90-of-sports-betting-models-fail-out-of-sample-lessons-from-150000-calibrated-horse-races-1ffl)
- **Direct 60-Day UK/IE Calibration CSV (`v1.0.0`)**: [`uk_60d_oos_sample.csv`](https://github.com/lrw98/uk-racing-oos-calibration-sample/releases/download/v1.0.0/uk_60d_oos_sample.csv)
- **Kaggle Public Dataset — UK & IE 60-Day Calibration (CC BY 4.0)**: https://www.kaggle.com/datasets/rongweiliang/uk-and-ie-horse-racing-60-day-calibration-fair-odds
- **Kaggle Public Dataset — Hong Kong 10-Season Track & Draw Bias (CC BY 4.0)**: https://www.kaggle.com/datasets/rongweiliang/hong-kong-horse-racing-10-season-track-and-draw-bias
