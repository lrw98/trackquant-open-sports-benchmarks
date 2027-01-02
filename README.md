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
| **🇦🇺 Australia Racing** | [au.pacequant.com](https://au.pacequant.com/) | `85,249` races | `202` OOS races: `#1 Win 39.6%` · `Top-3 Cov 73.3%` | [RSS](https://au.pacequant.com/rss.xml) · [llms.txt](https://au.pacequant.com/llms.txt) · [AI/MCP](https://au.pacequant.com/ai) |
| **🇯🇵 Japan Racing (JRA & NAR)** | [jp.pacequant.com](https://jp.pacequant.com/) | `10,371` races | `84` OOS races: `#1 Win 38.1%` · `Top-3 Cov 60.7%` | [RSS](https://jp.pacequant.com/rss.xml) · [llms.txt](https://jp.pacequant.com/llms.txt) · [AI/MCP](https://jp.pacequant.com/ai) |
| **🇫🇷 France Racing (PMU Galop & Trot)** | [fr.pacequant.com](https://fr.pacequant.com/) | `4,105` races | `100` OOS races: `#1 Win 25.0%` · `Top-3 Cov 56.0%` | [RSS](https://fr.pacequant.com/rss.xml) · [llms.txt](https://fr.pacequant.com/llms.txt) · [Quinté+](https://fr.pacequant.com/quinte) |
| **🇬🇧🇮🇪 UK & Ireland Racing** | [pacequant.com/uk](https://pacequant.com/uk/) | `10,073+` races · Free 60-day CSV (`2,013` races / `19,104` runners) | `2,013` OOS races: Odds-Free LL `1.84664` · `#1 Win 32.44%` · Expected/Actual Wins `2,013.0 / 2,014` | [60d CSV](https://pacequant.com/uk/samples/uk_60d_oos_sample.csv) · [Developers](https://pacequant.com/uk/developers) · [RSS](https://pacequant.com/uk/rss.xml) · [llms.txt](https://pacequant.com/uk/llms.txt) |
| **🇭🇰 Hong Kong Racing** | [pacequant.com/hk](https://pacequant.com/hk/) | `10.3` seasons (`8,667` races / `105,810` runner records) | Pre-race SHA-256 archived cards, 3 independent rating axes (sectional speed, jockey/trainer & barrier draw, pace), free 10-season fast lookup (`/senior`, `/ask`) | [Fast Lookup](https://pacequant.com/hk/senior) · [Proof](https://pacequant.com/hk/proof) · [RSS](https://pacequant.com/hk/rss.xml) · [llms.txt](https://pacequant.com/hk/llms.txt) |
| **🇺🇸 US NBA & MLB Simulation** | [propmonte.com](https://propmonte.com/) | 10,000-draw conditional player distributions & 2–6 pick same-game correlation | Pre-tip SHA-256 NBA Scorecard (`2026-12-27`): `65.2%` (`107/164`) on `>=58%` high-conviction calls (`219` graded, `16` DNP voids) | [NBA Board](https://propmonte.com/nba) · [No-Vig](https://propmonte.com/tools/no-vig) · [+EV & Kelly](https://propmonte.com/tools/ev-calculator) · [2-6 Sim](https://propmonte.com/nba/tools/parlay-simulator) · [Recap](https://propmonte.com/nba/recap) · [RSS](https://propmonte.com/rss.xml) · [llms.txt](https://propmonte.com/llms.txt) |

- **Global Hub & Aggregated Index**: [https://pacequant.com/](https://pacequant.com/) ([Global RSS](https://pacequant.com/rss.xml) · [Global llms.txt](https://pacequant.com/llms.txt) · [Benchmarks JSON](https://pacequant.com/api/v1/benchmarks))
- **Dedicated UK 60-Day OOS CSV Repository**: [lrw98/uk-racing-oos-calibration-sample](https://github.com/lrw98/uk-racing-oos-calibration-sample)

---

## 2. 15-Second Live Verification (Zero Dependencies)

Run the included Python 3 standard-library script to pull live benchmark JSON, check `llms.txt` / `rss.xml` endpoints across all 6 portals, and inspect zero-margin Fair Odds (`1 / p`):

```bash
python3 verify_live_benchmarks.py
```

Or query the live Global Benchmarks JSON directly:

```bash
curl -sS https://pacequant.com/api/v1/benchmarks | python3 -m json.tool
```

---

## 3. Connect AI Agents via Remote HTTP MCP or OpenAPI 3.1

TrackQuant exposes an official **OpenAPI 3.1** schema and a **Remote HTTP JSON-RPC 2.0 MCP Server** with `$0` free starter keys (`300 credits/month`, unlocking Races 1–2, Race 3 member bonus, venue draw bias, and settled OOS history):

- **OpenAPI 3.1 Spec**: `https://pacequant.com/api/v1/openapi.json`
- **Remote HTTP MCP Endpoint**: `POST https://pacequant.com/api/mcp`
- **Free $0 Starter API Key & Guides**:
  - Claude Connectors & Remote MCP: [https://pacequant.com/ai/claude](https://pacequant.com/ai/claude)
  - ChatGPT Custom GPT Actions: [https://pacequant.com/ai/chatgpt](https://pacequant.com/ai/chatgpt)
  - Google Gemini Function Calling: [https://pacequant.com/ai/gemini](https://pacequant.com/ai/gemini)
  - DeepSeek Tool Calling: [https://pacequant.com/ai/deepseek](https://pacequant.com/ai/deepseek)
  - X Grok Audit Prompts: [https://pacequant.com/ai/grok](https://pacequant.com/ai/grok)

See [`mcp-config.example.json`](./mcp-config.example.json) for a copy-paste MCP client configuration.

---

## 4. Free Interactive Research Tools (No Login Required)

- **Hong Kong 10-Season Big-Text Fast Q&A**: [https://pacequant.com/hk/senior](https://pacequant.com/hk/senior)
- **UK & Ireland 90+ Racecourse Empirical Draw & Going Tables**: [https://pacequant.com/uk/courses](https://pacequant.com/uk/courses)
- **US NBA & MLB Free No-Vig Fair Odds & Implied Probability Calculator**: [https://propmonte.com/tools/no-vig](https://propmonte.com/tools/no-vig)
- **US Sports Free Expected Value (+EV) & Fractional Kelly Criterion Calculator**: [https://propmonte.com/tools/ev-calculator](https://propmonte.com/tools/ev-calculator)
- **NBA & MLB 2–6 Pick Same-Game Correlation Simulator**: [https://propmonte.com/nba/tools/parlay-simulator](https://propmonte.com/nba/tools/parlay-simulator)
- **60-Second Blind Fair-Odds Calibration Challenge**: [AU](https://au.pacequant.com/challenge) · [JP](https://jp.pacequant.com/challenge) · [FR](https://fr.pacequant.com/challenge)
- **Public Live Level-Stakes ROI & CLV Scoreboards**: [Global Track Record](https://pacequant.com/track-record) · [HK Scoreboard](https://pacequant.com/hk/scoreboard) · [UK Scoreboard](https://pacequant.com/uk/scoreboard)
- **SHA-256 Pre-Race Cryptographic Proof Ledgers**: [HK](https://pacequant.com/hk/proof) · [UK](https://pacequant.com/uk/proof) · [AU](https://au.pacequant.com/proof) · [JP](https://jp.pacequant.com/proof) · [FR](https://fr.pacequant.com/proof)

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

- 🇬🇧 **UK & Ireland 60-Day OOS Calibration Sample (`v1.0.0`, 2,013 Races / 19,104 Runners)**: [lrw98/uk-racing-oos-calibration-sample](https://github.com/lrw98/uk-racing-oos-calibration-sample) → Live API & CSV docs: [pacequant.com/uk/developers](https://pacequant.com/uk/developers)
- 🇭🇰 **Hong Kong 10-Season Sha Tin & Happy Valley Track/Draw/Pace Open CSV**: [lrw98/hk-racing-10season-track-draw-bias](https://github.com/lrw98/hk-racing-10season-track-draw-bias) → Live bilingual directory: [pacequant.com/hk/stats](https://pacequant.com/hk/stats) · [Active Horses](https://pacequant.com/hk/stats/horses) · [Top Jockeys](https://pacequant.com/hk/stats/jockeys)
- 🇺🇸 **PropMonte NBA & MLB 10,000-Draw Monte Carlo Benchmarks**: [lrw98/propmonte-nba-mlb-simulation-benchmarks](https://github.com/lrw98/propmonte-nba-mlb-simulation-benchmarks) → Live Terminal: [propmonte.com](https://propmonte.com)

## Official MCP Registry & Technical Publications

- **Official MCP Registry**: [`io.github.lrw98/trackquant-racing-mcp`](https://registry.modelcontextprotocol.io/v0/servers?search=trackquant) — Remote Streamable HTTP endpoint `https://pacequant.com/api/mcp` (`get_oos_benchmarks` keyless, 0 credits) · [Setup Docs](https://pacequant.com/ai/mcp) · [OpenAPI 3.1](https://pacequant.com/api/v1/openapi.json)
- **TensorBlock MCP Directory**: [TrackQuant MCP Profile](https://tensorblock.co/mcp/servers/trackquant-win-ai-mcp-bc82dd6b)
- **Technical Write-up (Dev.to)**: [Why 90% of Sports Betting Models Fail Out-of-Sample: Lessons from 150,000+ Calibrated Horse Races](https://dev.to/trackquant/why-90-of-sports-betting-models-fail-out-of-sample-lessons-from-150000-calibrated-horse-races-1ffl)
- **Direct 60-Day UK/IE Calibration CSV (`v1.0.0`)**: [`uk_60d_oos_sample.csv`](https://github.com/lrw98/uk-racing-oos-calibration-sample/releases/download/v1.0.0/uk_60d_oos_sample.csv)
- **Kaggle Public Dataset — UK & IE 60-Day Calibration (CC BY 4.0)**: https://www.kaggle.com/datasets/rongweiliang/uk-and-ie-horse-racing-60-day-calibration-fair-odds
- **Kaggle Public Dataset — Hong Kong 10-Season Track & Draw Bias (CC BY 4.0)**: https://www.kaggle.com/datasets/rongweiliang/hong-kong-horse-racing-10-season-track-and-draw-bias
