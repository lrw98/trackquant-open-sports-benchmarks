# PaceQuant, TrackData & PropMonte — Open Sports Probability Calibration Benchmarks + Remote MCP / OpenAPI Hub

[![Independent Research](https://img.shields.io/badge/type-Independent%20Sports%20Statistics%20SaaS-0f172a)]()
[![Zero Bookmaker Links](https://img.shields.io/badge/affiliates-Zero%20Bookmaker%20Links-15803d)]()
[![MCP & OpenAPI 3.1](https://img.shields.io/badge/interface-HTTP%20MCP%20%2B%20OpenAPI%203.1%20%2B%20Calibrated%20CSV-0284c7)]()

Public out-of-sample (OOS) calibration summaries, machine-readable endpoints (`OpenAPI 3.1`, remote `Streamable-HTTP MCP`, calibrated `CSV` feeds, `llms.txt`, `RSS 2.0`), and reproducible verification scripts covering **6 independent quantitative sports & horse racing research portals** across UK & Ireland, Hong Kong, Australia (`PaceQuant Australia`), Japan, France, and US NBA/MLB.

> **Strict Positioning**: Every portal listed here is an **independent historical sports data & statistical research software tool**. None of these sites accept wagers, operate as bookmakers/sportsbooks, include bookmaker affiliate links, or promise financial returns. Good days and bad days are archived transparently under pre-race SHA-256 cryptographic hashes.

---

## 1. Live Multi-Market Portal Matrix & Verified OOS Benchmarks

| Market | Live Portal | Historical Corpus | Recent Verified Out-of-Sample Benchmark | Open Machine-Readable Feeds |
| :--- | :--- | :--- | :--- | :--- |
| **🇬🇧🇮🇪 UK & Ireland Racing** | [pacequant.com/uk](https://pacequant.com/uk/) | `10,073+` races · Free 60-day CSV (`2,013` races / `19,104` runners) | `2,013` OOS races: Odds-Free LL `1.84664` · `#1 Win 32.44%` · Expected/Actual Wins `2,013.0 / 2,014` | [60d CSV](https://pacequant.com/uk/samples/uk_60d_oos_sample.csv) · [Developers & MCP](https://pacequant.com/uk/developers) · [OpenAPI](https://pacequant.com/uk/api/v1/openapi.json) · [Scoreboard](https://pacequant.com/uk/scoreboard) |
| **🇭🇰 Hong Kong Racing** | [pacequant.com/hk](https://pacequant.com/hk/) | `10.3` seasons (`8,667` races / `105,810` runner records) | Pre-race SHA-256 archived cards, 3 independent rating axes (sectional speed, jockey/trainer & barrier draw, pace), 10-season fast lookup | [Developers & MCP](https://pacequant.com/hk/developers) · [OpenAPI](https://pacequant.com/hk/api/v1/openapi.json) · [Scoreboard](https://pacequant.com/hk/scoreboard) · [Proof](https://pacequant.com/hk/proof) |
| **🇦🇺 PaceQuant Australia** | [pacequant.com/au](https://pacequant.com/au) (`au.pacequant.com`) | `85,249` races | `202` OOS races: `#1 Win 39.6%` · `Top-3 Cov 73.3%` | [Developers](https://au.pacequant.com/developers) · [RSS](https://au.pacequant.com/rss.xml) · [llms.txt](https://au.pacequant.com/llms.txt) · [Proof](https://au.pacequant.com/proof) |
| **🇯🇵 Japan Racing (JRA & NAR)** | [pacequant.com/jp](https://pacequant.com/jp) (`jp.pacequant.com`) | `10,371` races | `84` OOS races: `#1 Win 38.1%` · `Top-3 Cov 60.7%` | [Developers](https://jp.pacequant.com/developers) · [RSS](https://jp.pacequant.com/rss.xml) · [llms.txt](https://jp.pacequant.com/llms.txt) · [Proof](https://jp.pacequant.com/proof) |
| **🇫🇷 France Racing (PMU Galop & Trot)** | [pacequant.com/fr](https://pacequant.com/fr) (`fr.pacequant.com`) | `4,105` races | `100` OOS races: `#1 Win 25.0%` · `Top-3 Cov 56.0%` | [Developers](https://fr.pacequant.com/developers) · [Quinté+](https://fr.pacequant.com/quinte) · [RSS](https://fr.pacequant.com/rss.xml) · [llms.txt](https://fr.pacequant.com/llms.txt) |
| **🇺🇸 US NBA & MLB Simulation** | [propmonte.com](https://propmonte.com/) | 10,000-draw conditional player distributions & 2–6 pick same-game correlation | Pre-tip SHA-256 NBA Scorecard (`2026-12-27`): `65.2%` (`107/164`) on `>=58%` high-conviction calls (`219` graded, `16` DNP voids) | [NBA Board](https://propmonte.com/nba) · [No-Vig](https://propmonte.com/tools/no-vig) · [+EV & Kelly](https://propmonte.com/tools/ev-calculator) · [Recap](https://propmonte.com/nba/recap) |

- **Global Hub & Developer API Portal**: [https://pacequant.com/developers](https://pacequant.com/developers) ([Track Record](https://pacequant.com/track-record) · [Benchmarks JSON](https://pacequant.com/api/v1/benchmarks))
- **Dedicated UK 60-Day OOS CSV Repository**: [lrw98/uk-racing-oos-calibration-sample](https://github.com/lrw98/uk-racing-oos-calibration-sample)

---

## 2. 15-Second Live Verification & Python MCP Quickstart (Zero Dependencies)

Run the included Python 3 standard-library verifier to pull live benchmark JSON, validate all 3 OpenAPI 3.1 specs, test keyless JSON-RPC 2.0 `tools/list` across Global/UK/HK Remote MCP servers, and check RSS/llms.txt endpoints:

```bash
python3 verify_live_benchmarks.py
```

Run the Python developer quickstart (works keyless for public benchmarks & R1 showcase, or streams full Fair-Odds JSON & Calibrated CSV when `PACEQUANT_API_KEY` is set):

```bash
python3 examples/pacequant_quickstart.py
```

---

## 3. Developer & Agent Team Pro API Tiers (`$0` Sandbox → `$99–$299` Prepaid 30-Day Passes)

All PaceQuant API & MCP tiers use **100% one-time prepaid 30-day passes (zero auto-renewal, instant self-serve SHA-256 hashed Bearer keys)**:

| Scope | Portal | Free Sandbox (`$0`) | Developer / Quant Pro (`~$99 / 30d`) | Agent Team & Desk Pro (`~$299 / 30d`) |
| :--- | :--- | :--- | :--- | :--- |
| **Global Multi-Market** (`AU · JP · FR` + benchmarks) | [pacequant.com/developers](https://pacequant.com/developers) | Keyless OOS + R1–R2 preview (`300` starter credits) | **US$99 / 30d** (`100,000` credits + All-Market Web VIP) | **US$299 / 30d** (`300,000` credits + multi-agent MCP + All-Market Web VIP) |
| **UK & Ireland Dedicated** (`Flat · AW · Jumps`) | [pacequant.com/uk/developers](https://pacequant.com/uk/developers) | Keyless MCP `get_scoreboard_benchmark` & R1 + 2,013-race OOS CSV | **£79 / 30d** (`15,000` JSON/MCP calls + Live Fair-Odds & CSV feed) | **£239 / 30d** (`150,000` calls, `60 rpm`, multi-agent MCP & CSV) |
| **Hong Kong Dedicated** (`Sha Tin · Happy Valley` + 10.3y DB) | [pacequant.com/hk/developers](https://pacequant.com/hk/developers) | Keyless MCP `get_scoreboard_benchmark` & R1 showcase | **HK$680 / 30d** (`10,000` calls + `1,000` History Q&A + CSV + Web VIP) | **HK$2,280 / 30d** (`100,000` calls + `10,000` History Q&A + `60 rpm`) |

### Remote Streamable-HTTP MCP Endpoints & OpenAPI 3.1 Specs
- **Global**: `POST https://pacequant.com/api/mcp` · OpenAPI: `https://pacequant.com/api/v1/openapi.json`
- **UK & Ireland**: `POST https://pacequant.com/uk/api/mcp` · OpenAPI: `https://pacequant.com/uk/api/v1/openapi.json`
- **Hong Kong**: `POST https://pacequant.com/hk/api/mcp` · OpenAPI: `https://pacequant.com/hk/api/v1/openapi.json`

See [`mcp-config.example.json`](./mcp-config.example.json) for a copy-paste Claude / Cursor / Windsurf / Agent SDK configuration.

---

## 4. Free Interactive Research Tools & Public CLV Scoreboards (No Login Required)

- **Public Live Level-Stakes ROI & CLV Scoreboards**: [Global Track Record](https://pacequant.com/track-record) · [UK Scoreboard](https://pacequant.com/uk/scoreboard) · [HK Scoreboard](https://pacequant.com/hk/scoreboard)
- **SHA-256 Pre-Race Cryptographic Proof Ledgers**: [UK](https://pacequant.com/uk/proof) · [HK](https://pacequant.com/hk/proof) · [AU](https://au.pacequant.com/proof) · [JP](https://jp.pacequant.com/proof) · [FR](https://fr.pacequant.com/proof)
- **Hong Kong 10-Season Big-Text Fast Q&A**: [https://pacequant.com/hk/senior](https://pacequant.com/hk/senior)
- **UK & Ireland 90+ Racecourse Empirical Draw & Going Tables**: [https://pacequant.com/uk/courses](https://pacequant.com/uk/courses)
- **US NBA & MLB Free No-Vig Fair Odds & +EV Calculators**: [No-Vig](https://propmonte.com/tools/no-vig) · [+EV & Kelly](https://propmonte.com/tools/ev-calculator)

---

## 5. Companion Open Data Repositories & Kaggle Datasets

- 🇬🇧 **UK & Ireland 60-Day OOS Calibration Sample (`v1.0.0`, 2,013 Races / 19,104 Runners)**: [lrw98/uk-racing-oos-calibration-sample](https://github.com/lrw98/uk-racing-oos-calibration-sample)
- 🇭🇰 **Hong Kong 10-Season Sha Tin & Happy Valley Track/Draw/Pace Open CSV**: [lrw98/hk-racing-10season-track-draw-bias](https://github.com/lrw98/hk-racing-10season-track-draw-bias)
- 🇺🇸 **PropMonte NBA & MLB 10,000-Draw Monte Carlo Benchmarks**: [lrw98/propmonte-nba-mlb-simulation-benchmarks](https://github.com/lrw98/propmonte-nba-mlb-simulation-benchmarks)
- **Kaggle Public Dataset — UK & IE 60-Day Calibration (CC BY 4.0)**: https://www.kaggle.com/datasets/rongweiliang/uk-and-ie-horse-racing-60-day-calibration-fair-odds
- **Kaggle Public Dataset — Hong Kong 10-Season Track & Draw Bias (CC BY 4.0)**: https://www.kaggle.com/datasets/rongweiliang/hong-kong-horse-racing-10-season-track-and-draw-bias
- **Official MCP Registry**: [`io.github.lrw98/trackquant-racing-mcp`](https://registry.modelcontextprotocol.io/v0/servers?search=trackquant)

---

## 6. Statutory Disclosures & Non-Affiliation

All portals are independent sports historical data and statistical analytics software only — zero wagers accepted, zero bookmaker affiliate links, zero affiliation with HKJC, BHA, HRI, Racing Australia, TAB, JRA, NAR, France Galop, LeTROT, PMU, NBA, MLB, NBPA, or MLBPA.

- **Hong Kong (`18+`)**: Independent statistical research tool; not affiliated with HKJC. Ping Wo Fund Helpline: **`1834 633`**.
- **UK & Ireland (`18+`)**: UK BeGambleAware / GamCare: **`0808 8020 133`** | Ireland GamblingCare.ie: **`1800 936 725`**.
- **Australia (`18+`)**: PaceQuant Australia — non-wagering statistical analytics SaaS. Gambling Help Online: **`1800 858 858`** (`gamblinghelponline.org.au`).
- **Japan (`20歳以上` — 競馬法第28条)**: 20歳未満の勝馬投票券購入は法律で禁止。JRA/NAR 非提携の独立統計分析。相談窓口：**`0570-064-556`**.
- **France (`18+`, Interdit aux mineurs -18 ans)**: Analyse statistique indépendante, sans affiliation avec France Galop / LeTROT / PMU. Joueurs Info Service : **`09 74 75 13 13`** (appel non surtaxé).
- **United States (`18+` / `21+` in select states)**: Independent statistical & fantasy research software only. Problem Gambling Helpline: **`1-800-GAMBLER`** (NCPG).
