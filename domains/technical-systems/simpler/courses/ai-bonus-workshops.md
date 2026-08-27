# AI Bonus Workshops — "Build Your Own AI Chief of Staff" (Simpler Trading / Squeeze Intel) — distilled notes

Sources (`AI Bonus Workshops/`, 36 pdf + 5 md + 3 txt + 1 zip; numbered 00–42 in reading order). Instructor: John Carter, with Darrell Gum (tech moderator) and "Pug" (JC's production orchestrator agent, answering live in chat). Dates: pre-class email Jul 2026; Class Part 1 Jul 13 2026; Part 2 Jul 16 2026; follow-up session Aug 4 2026; deep-dive pack Aug 8 2026. Tags: `[NN p.N]` = document number and page; `[NN.md]` for markdown; `[kit:path]` for the starter-kit zip; `[chat 07-13]`, `[chat 07-16]`, `[chat 08-04]` for the three chat logs.

Template adapted: this is a tooling/method course, not a trade setup. Sections: thesis → per-workshop method summaries → prompt library → tooling/data → security rules → trading-specific patterns → numbers → SpotGamma/ORATS/TrendSpider mapping → testable hypotheses → contradictions → open questions. Setup-only docs (13, 14, 15, 21, 22 steps, 09 email steps, 10 classroom rules, 12 superseded upgrade) are summarized in one line each.

---

## 1. Thesis (what Simpler teaches about AI for traders)
- An LLM is "a math program. Brilliant with language, blind to truth unless you make truth checkable." It is trained to please: "it wants to please you more than it wants to be right." [01 p.1–2]
- Chatbot → operator: the goal is an **agent** (Claude Code in a folder) that remembers via files, runs a scheduled job, and has written gates — not better prompts. "It's not the prompt. It's the system." [30 p.4; 31 p.6]
- "The model forgets. The system remembers." Continuity lives in files (instructions, memory notes, debt log, run logs); "the 'compounds while you sleep' magic happens in artifacts, not in the model." [30 p.14; 31 p.5]
- Security first, structurally: the **dangerous triangle** = private data + untrusted input + an exit door. Cut a leg (drafts-only, no send) rather than asking the model to behave. [31 pp.8–11; kit:kb/security-baseline.md]
- Division of labor that never changes: "AI drafts, you verify, you decide." [01 p.8] For traders: "I let it run my morning report. I do not let it decide a trade." [31 p.14]
- Trading-specific: full analysis, zero verdicts; grade plan-adherence, never P&L; read-only/notify-and-journal before any execution. [31 p.23; 41 p.1–2; kit:templates/CLAUDE.template.md rules 7–8]

## 2. Per-workshop summaries (method content only)

### 00 START HERE (3 pp) — reading map
Read order: 14 → 02 → 03 (kit) → 15/13 if stuck → 01, 04, 07 week 1 → 29 for project #2 → 32–42 one at a time → 22/17/18/19/20/23/24/25/26–28/30–31 as needed; 09/10/11 reference; 05/12 superseded. [00 pp.1–3]

### 01 AI 101 for Traders (8 pp) — prompting fundamentals
- Prompt against sycophancy: "evaluate this setup — bull case and bear case," not "why is this great?"; "Argue against this"; "If you don't have solid information, say so — don't guess." [01 p.2]
- The "superpower": turning chaos into structure — 20-min voice ramble → journal entry; 8 tabs → one summary with disagreements flagged. [01 p.2]
- Nine web-chat habits: talk instead of type (4× faster); upload images/docs (screenshot the chart, the error, the statement); one conversation per topic; make it interview you ("ask me the five questions you need"); treat first answer as draft; ask the dumb question; critique your own work ("what's weak here?"); let it write the prompt; ask for ten options. [01 p.3]
- Five tools and their lane (July 2026 snapshot): Claude = careful analyst / long docs / 1M-token context on $20 Pro; ChatGPT = generalist, images; Perplexity = live cited search; Gemini = inside Google apps, best free tier; Grok = live X sentiment, "great scout, bad accountant." Build on one (Claude), borrow the rest; $20–40/mo covers a stack. [01 pp.3–6]
- **Five-part prompt**: ROLE, CONTEXT, TASK, FORMAT, CONSTRAINTS. Constraint example for money: "Don't invent prices. Don't compute Greeks. If you don't have current data, say so instead of guessing." [01 p.6]
- Worked strong prompt (NVDA earnings, defined-risk spreads, $10K max risk, table of structure/thesis/max risk/what kills it, no invented IV). [01 p.6]
- **Debrief questions** after any answer: "What concerns you about this?" "What did you assume that I didn't tell you?" "Argue the other side." "What information would change your answer?" "How confident are you, and what's the weakest link?" "What question should I have asked instead?" [01 p.7]
- Five traps: invented prices/numbers; fabricated citations; context collapse; math errors (AI explains, platform computes); temporal disorientation. One-line defense: "Be specific about WHEN this information is from." [01 pp.7–8]

### 02 / 03 Orchestrator Starter Kit (3 pp + zip v0.3.10, 2026-07-31)
- Four steps: unzip to a permanent folder; Claude desktop → Code tab; open the kit folder (the one with START-HERE.md); type `walk me through setup` → 15–20 min interview. "You will not edit a single file, today or ever." [02 p.1]
- Kit contents: CLAUDE.md (rules; replaced by interview output), GATES.md, memory/ (plain files + MEMORY.md index), kb/ (troubleshooting, faq, landmines, security-baseline), templates/, onboarding/ (INTERVIEW.md, PERSONALITIES.md), EXPLAINERS.md, VERSION, .claude/commands/{stuck,debrief}.md, .claude/settings.json. [02 p.2; kit]
- House rules: never hand-edit; nothing connects to money; week 1 = read & draft only; `/stuck` self-diagnoses. [02 p.2]
- **Standing rules shipped in CLAUDE.template.md** (12): 1 never invent facts; 2 memory is the files (read MEMORY.md at session open; auto-save durable facts; update not stack; absolute dates); 3 GATES.md absolute; 4 training wheels week 1 (outranks even an explicit "send it"); 5 fail loud; 6 simplest version first; **7 charts & trades: full analysis, zero verdicts — then ask "What's your plan? What size? Where are you wrong — and what happens then?"**; **8 guard the process not the P&L; name make-it-back language**; 9 key protocol (secrets.env lockbox, never echo a key, one home per key); 10 monthly memory tune-up (~25 notes or 1 month); 11 bookmark (`memory/current-project.md`) and offer session resets; 12 one pitch a week. [kit:templates/CLAUDE.template.md]
- **Built-in gates** (never removed): send anything; spend/move money; delete/overwrite outside the folder; post publicly; connect a new account; change the gates. [kit:templates/GATES.template.md]
- Pre-approved permissions (`.claude/settings.json`): defaultMode acceptEdits; Bash allow for ls, dir, cat, mkdir, open, start, notepad, python, python3, node, npm run. [kit:.claude/settings.json]
- **/debrief** (end-of-day, 5 min, in the assistant's voice): 1 the tape (fills); 2 plan vs reality per trade (in plan? planned size? exit by rules or feelings?); 3 mental-capital audit (open positions nagging you, red trades held overnight on hope); 4 reset on losing days (wins/losses random, judge over 25-trade blocks, kill non-working trades, make-it-back = dopamine); 5 exactly ONE thing for tomorrow, said back; 6 append 5-line summary to `memory/debriefs.md`; flag a pattern when it appears 3×. Hard rule: grade plan-following, never P&L. [kit:.claude/commands/debrief.md]

### 04 Things You Can Do With An Agent (4 pp) + JC's three builds
- 32-item menu; pick ONE, make it "boringly reliable," then the next. [04 pp.1–2, 4]
- Build 1 — health records → wiki + dashboard + nightly literature job with verified citations; plain files only, no IDs/insurance in the folder; set the "help improve Claude" toggle on purpose. [04 pp.2–3]
- Build 2 — ~10 paid research subscriptions → read-only inbox → one pre-open digest: "what matters today, where the sources agree — and the gold, where they disagree." [04 p.3]
- Build 3 — 6:00 AM morning report from read-only calendar/todo/email: first thing today, overnight, decisions waiting (options + recommendation), emails needing me **with drafts**; "it never sends anything itself. That rule is permanent." [04 p.4]
- Smaller: post-meeting action items with transcript links + preview; cross-project "fix later" sweep; **watchdog that verifies daily jobs produced output** — "'it ran but nothing shipped' is the failure you never see coming." [04 p.4]

### 05 latest-info (3 pp) — dated facts (verified 2026-07-13)
Claude Pro $20/mo ($17 annual) = the class; Max 5× $100, Max 20× $200; free plan has no Code tab; Git required (Windows always, many Macs); Mac mini M4 base $599 sufficient for always-on. Five "ask your agent" questions: "Something broke … figure out what happened and fix it"; "Walk me through what you did this morning, in plain English"; "three ways we could improve my morning report"; "What did we set up last time?"; "What should I be asking you to do that I'm not?" [05 pp.1–3]

### 06 Landmines (2 pp) — 14 rules
Everyone: 1 "it says it worked" ≠ proof (check the artifact, today's date); 2 the agent's error explanation is a guess — see the real error; 3 never important math "in its head"; 4 one working thing then the next; 5 don't reorganize files by hand; 6 clean memory by moving not deleting; 7 app updates change things; 8 back up the folder weekly. Always-on: 9 "works when I test it" ≠ works on a schedule (stripped environment); 10 macOS permission prompts strand jobs; 11 pin versions on the unattended box; 12 a monitor must not depend on what it monitors; 13 exit-clean ≠ delivered; 14 don't route secrets through consumer sync apps. [06 pp.1–2]

### 07 What You Inherit (2 pp)
Interview method; memory as visible files; gates; blast-radius thinking; week-1 training wheels; never-invent + fail-loud; dangerous-triangle model; .gitignore before any commit; one-job-first; verify artifact not claim; /stuck; scar list; the flywheel **notice → propose → approve → write it down → permanent**. "The two things that make it yours aren't downloadable: the judgment you encode … and the trust you promote one task at a time." [07 pp.1–2]

### 08 Codex Translation (2 pp)
CLAUDE.md → AGENTS.md; .claude/agents → ~/.codex/agents TOML; commands → skills; MCP identical; scheduled tasks → Codex cloud workflows; memory files identical; gates → AGENTS.md section + sandbox modes; ChatGPT Plus $20 covers Codex. Security module transfers 100%. [08 pp.1–2]

### 09 / 10 / 11 Squeeze Intel papers (reference)
- Pre-class checklist: paid Claude, desktop app, Git (Windows), 60-second test prompt ("introduce yourself and tell me one thing you can do that the Claude website can't"), kit ZIP unopened, two homework answers: the ONE daily thing to hand off, and what it must NEVER do without asking. [09 pp.1–5]
- Squeeze Intel product: nightly (~4:30 PM CT) report with Top Picks (options strategy, entry, target, stop), "dealer map" (GEX/gamma), options flow, news, risk; Portfolio Updates; Deep Dives; Market Regime; Squeeze Master Table; alert room / mobile app. Workshop dates Jun 30 and Jul 23 2026, 2–4:30 CT. [10 pp.1–2; 11 pp.1–2]
- Pug on the engine (chat): pending picks expire after **5 trading days** unfilled; option DTE is calendar days; watchlist rows have no entry until "promoted to pending"; every pick graded by written criteria with outcomes tracked; fills verified against Unusual Whales 1-minute bars (USB $63.51 at 9:49 ET example, RTH-only rule held). [chat 08-04]

### 12 upgrade-to-v0.3.md — superseded by kit v0.3.10 (adds rules 9–12, engagement rules, settings.json). [12.md]
### 13 / 14 / 15 — rescue (Homebrew/Git stuck states), ELI5 setup, 40-item setup FAQ. Setup only. [13–15]

### 17 Find Your Avoidance Pattern (md) — four chained prompts
Tony Robbins Six Core Needs (certainty, variety, significance, connection, growth, contribution). Prompt 1 Dominant Need Analyzer (evidence-based, not self-report; inputs: what you spend time on, what you avoid, what energizes/drains, a surprising decision) → Prompt 2 Decision Pattern Auditor (three recent decisions: strategic vs need-driven) → Prompt 3 Hidden Payoff Decoder (where stuck longest, what need the stuckness feeds, what moving forward threatens) → Prompt 4 Decision Recalibrator (the avoided decision, the need creating resistance, the intention reframe, first action this week, one-sentence commitment). Substitute "trading" for "business": "the setups you won't take, the size you won't put on, the journal you won't keep." Run one question at a time; "do not soften the diagnosis." [17.md]

### 18 Memory Upgrade — Smarter Recall (md, 2026-07-16)
- Problem: reading the full index every session stops scaling (Pug crossed **214 notes**). Fix = retrieval: rank notes by **Match × Freshness × Variety**; notes typed `preference` / `fact` (age slowly) / `status` (ages fast). New behaviors: retrieve before jobs ("Step 0 — prime from memory"); "what do you know about X?" returns ranked, dated, de-duplicated list; monthly tune-up targets status notes. [18.md]
- Production version: ~300-line stdlib Python, **BM25 × type-aware temporal decay × MMR**, top-k in ~63 ms over 214 files; hook injects top 5 into every specialist sub-agent at spawn. Judgment version equals script version under ~100 notes; past ~100, ask the assistant to build the script. Idea credited to xAI's open-sourced agent. [18.md]

### 19 Codex as Second Reviewer (md, 2026-07-16)
- Why: a model checking itself "re-walks the same reasoning that produced the mistake." Codex caught a trading-pipeline bug "four rounds of my own assistant's review had missed" (would have passed bad data as good); another build needed four Codex rounds. "The reviewer doesn't have to be smarter. It has to be independent." [19.md]
- Rules: **one writer per folder** (Claude writes, Codex reads); findings are leads not verdicts (verify before acting); disagreement is information (show both, say which you believe); reviewer sees code only — never memory/, secrets.env, personal notes. Trigger: "have Codex review this" after anything load-bearing (unattended jobs, multi-session builds). Codex CLI via npm `@openai/codex`, read-only mode; check `codex --help` (flags rot). Production extras: definition-of-done handed to reviewer, validation labeled by evidence strength (end-to-end / mocked / not-run), sign-off tiers by blast radius. [19.md]

### 20 The Board Review (md, 2026-07-16) + 39 Build Your Own Board Review (Aug 8)
- Two facts: confidence ≠ correctness; mistakes are systematic. Goal is not "which AI is right" but **where they disagree** — "disagreement is a map of exactly where the risk in your decision is hiding." [20.md]
- When: real money, hard to reverse, multi-day plans. Not for routine. [20.md]
- Free copy-paste flow: "board review this" → assistant writes a **scrubbed** briefing pack (no names/keys/memory) topped with adversarial instructions ("find what's wrong … strongest case against … what evidence would change the answer") → paste into 1–3 other vendors' AIs (one with live search = evidence seat) → paste replies back → synthesis: agree / diverge (flagged) / recommendation survived or revised. Verdict stays with the owner; a reversed recommendation becomes a memory note. [20.md]
- **Critic prompt** (39): "You did not write this plan and you may not rewrite it. Your only job is to attack it. THE PLAN: […] 1. What breaks first, and under what conditions? 2. What is this plan assuming that nobody has verified? 3. What is the weakest claim a skeptic would go after? Rules: report problems, do not edit or improve anything. 'Looks good' is a failed review — if you find nothing wrong, name the one test you would run before trusting it." [39 pp.1–2]
- Graduated board: seats Correctness (different vendor: "where is this factually or logically wrong?"), Risk (another vendor: "worst realistic outcome"), Survivability (third vendor: "will this survive a tired human on a bad day?"), Research (Perplexity-type, cited facts, doesn't vote). Keep a dated `reviews/YYYY-MM-DD-topic.md` noting which model said what. Rules: reviewer read-only; splits escalate, never average; note which model said what. [39 pp.2–3]
- Pug's production board: GPT, Grok, Gemini as judges + Perplexity as librarian; independence enforced (no model sees another's answer first); directors briefed with charter and known-debt files. [20.md; chat 08-04 3:33 PM]

### 22 / 21 Graduate to the Terminal + Quick Card (7 pp + 3 pp)
"Your assistant was never in the app. It was always in the folder." Terminal adds exactly three things: cron with nothing open; runs on a machine not in front of you; other programs can call it. Install: Mac `curl -fsSL https://claude.ai/install.sh | bash`; Windows PowerShell `irm https://claude.ai/install.ps1 | iex`; verify `claude --version`; `cd "<folder>"` then `claude`; `claude -c` resumes; PATH fix `echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc`. Name trick: alias `scout="cd \"$HOME/Documents/Scout\" && claude"` (Mac) / PowerShell profile function. Conversations don't sync between app and terminal; memory files do. [22 pp.1–7; 21 pp.1–3]

### 23 Agent Tool Belt (2 pp)
`brew install jq ripgrep pandoc poppler tesseract imagemagick ffmpeg` (Mac; winget on Windows via the agent). poppler = read PDFs (broker statements); tesseract = OCR chart screenshots; pandoc = md → docx/pdf/html; jq = JSON feeds; ripgrep = "find every note where I mentioned NVDA"; imagemagick; ffmpeg (clip webinars for transcription). Standing rule: when the agent says "I could do that if I had X installed," say "install it" — but "explain it, then install it." [23 pp.1–2]

### 24 Credentials Setup (3 pp) + 35 Credential Hygiene Ladder (3 pp)
- Why agents balk: no authorization context + no hands (browser tool). Fix: `credentials.md` (site/URL/user/password/notes) + three CLAUDE.md lines (accounts I own; authorized when a task requires; never repeat/copy a password, never enter except that site's login page; **if login fails twice, stop**) + a browser tool (Playwright MCP in terminal; Chrome integration in the app, which can ride an already-logged-in browser). [24 pp.1–3]
- Ladder: **Rung 1 API key / structured export** (always look first: Settings → "API/Developer/Personal access tokens"); Rung 2 password-manager autofill (1Password/Bitwarden extension; the agent navigates, the vault types); Rung 3 stored-credential login automation (brittle: 2FA, bot checks, redesigns — "the lane to skip"); Rung 4 paste password in chat — never. Secrets by name (`SITE_PASSWORD` in `.env`), never by value; `.env` in `.gitignore` before first commit; **broker/bank logins stay off the ladder entirely**. [35 pp.1–3]
- Key protocol (31 p.40): say what you have, not the thing; assistant opens `secrets.env` on screen; you paste/save/close/say done; assistant confirms without peeking ("51 characters, starts with sk-"); a key that touched chat/email/screenshot gets replaced that day. [31 p.40]

### 25 Free Market Data Your Assistant Can Reach (9 pp, verified 2026-08-01)
| Source | Free tier (verbatim where quoted) | Key | Adapter | Trader use |
|---|---|---|---|---|
| SEC EDGAR | all; "10 requests/second"; sub-second submissions delay; **must declare User-Agent with email** | none | REST (community MCPs) | Form 4 open-market insider buys |
| US Treasury Fiscal Data | "open … no user account"; no rate limit | none | REST | bills vs notes cost of funding |
| BLS | 25 queries/day unregistered; 500/day registered; 50 req/10 s; keys expire yearly | optional | REST | CPI m/m into FOMC |
| FRED | ~800K series; rate limit unpublished ("120/min" is folklore) | free key | REST / community MCP | 10y–2y inversion history |
| Massive (ex-Polygon.io) | Stocks Basic $0: 5 calls/min, EOD, 2 yrs, all tickers; options tier same, **no greeks/live quotes/chain snapshots** | free key | **official** `massive-com/mcp_massive` (MIT) with Black-Scholes helpers | list Friday SPY chain closes; compute greeks yourself |
| Alpaca | paper account $100K fake; Basic data 200/min historical, 30 live symbols, history to 2016; real-time IEX only or 15-min SIP | email | **official** `alpacahq/alpaca-mcp-server`; **can place real orders — generate paper keys only, never live** | rehearse the plan |
| Tiingo | Starter $0: 50/hr, 1000/day, 500 symbols/mo, 1 GB/mo, 30+ yrs; internal use | free acct | REST | 20 years of SPY drawdowns |
| Alpha Vantage | **25 requests/day**; US quotes/options need entitlement; options paid | email | official `alphavantage/alpha_vantage_mcp` + hosted | one scheduled question/day |
| Finnhub | 60/min, 30/s global; news 1 yr + real-time; earnings calendar 1 mo; **OHLC candles/financials no longer free** | free key | REST | who reports in 21 days |
| Financial Modeling Prep | 250/day, EOD, 5 yrs, 500 MB/30 d; no options | free acct | REST | 5-yr revenue/FCF side by side |
| Tastytrade | funded accounts only for REST data; no delayed REST quotes; sandbox `api.cert.tastyworks.com` resets every 24 h, 15-min delayed; **no read-only live key** — any key can trade | account | third-party only | practice env only or skip |
| Interactive Brokers | funded IBKR Pro, paid data, desktop gateway; "experienced professional developers" | — | — | not a starting point |
- Traps: Cboe delayed-quote table — scraping "STRICTLY PROHIBITED … WILL BLOCK IP ADDRESSES"; yfinance — unofficial, breaks, "never build something you depend on top of it" (only easy free source of chains with IV); Nasdaq Data Link — 20 calls/10 min and 50/day **globally for all anonymous users**, mostly premium. [25 pp.7–8]
- Premium John uses: **Unusual Whales** (flow, dark pool, OI shifts, congressional trades; MCP-ready) and **Massive** paid (removes EOD cap, adds greeks/live chains; same adapter as free). [25 p.8]
- Start order: Treasury → FRED → Massive free; "skip everything else until one of those three stops being enough." [25 p.9]

### 26 Agent → Google Sheets (3 pp, verified 2026-08-03)
Apps Script mailbox: `function doPost(e){var sheet=SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];var data=JSON.parse(e.postData.contents);sheet.appendRow([new Date()].concat(data.row));return ContentService.createTextOutput("ok");}` → Deploy → Web app, Execute as Me, Access Anyone → copy `/exec` URL (append-only capability). Agent instruction: `curl -sL "URL" -H "Content-Type: application/json" -d '{"row": ["SPX", 7570.5, "long idea", "held above H2"]}'` — **never add `-X POST`** (redirect breaks confirmation though row lands). Log: today's levels, every agent trade idea BEFORE deciding, EOD what-happened-vs-what-it-said, scan results. "After thirty days you'll have … a timestamped record of every call, gradeable against what the market actually did." Never passwords/account numbers in a sheet. [26 pp.1–3]

### 27 Agent Health Board (3 pp)
Heartbeats, not spying: each machine posts one row (machine, OK/NEEDS ATTENTION, free disk, uncommitted changes, anything unusual); silence = alert; board is **read-only**. Level 2: latest-row-per-machine formula + conditional formatting red if >24 h. Level 3 (John's): git save-points flagged when uncommitted; scheduled heartbeats; **healthchecks.io** dead-man's-switch for the machine too dead to report. [27 pp.1–3]

### 28 Health Dashboard (3 pp)
Same mailbox pattern; Oura personal token; Apple Health export; agent regenerates one self-contained HTML dashboard daily. Rule: "Trends, not treatment"; no medical history in cloud sheets. [28 pp.1–3]

### 29 Ten Worked Examples (8 pp) — copy-paste prompts
1 Trading journal (no key): `journal/` one file per trade — ticker, date, what I saw, plan, size, how it ended; "interview me … one question at a time." 2 `/macro` board (FRED): 10y, 2y, spread, CPI y/y, unemployment, Fed funds; current, Δ1w, Δ1m + three sentences. 3 Treasury bills vs notes chart. 4 `/earnings` (Finnhub): watchlist reports in 21 days, BMO/AMC, flag ≤5 trading days. 5 EDGAR Form 4 open-market buys vs exercises/10b5-1, who/how much/price/% of stake. 6 EDGAR full-text search for a phrase ("pricing pressure," "reduced guidance") with quoted sentences + revenue trends. 7 Tiingo 20-yr SPY drawdowns ≥10%: start, depth, days to bottom, days to new high, median, worst, where we sit now. 8 Massive free chain ±5% for Friday with self-computed delta/theta, inputs shown, "explicit that this is end-of-day." 9 Alpaca paper: confirm paper balance first; place trade; journal; check daily; log expected vs actual. 10 Sunday briefing: macro changes, earnings next 2 weeks, insider buys, journal summary incl. plan adherence, <1 page, **draft before send**. Pattern: "reach something, think about it, write it down." Save winners as commands. [29 pp.1–8]

### 30 Chief of Staff Part 1 (26 slides) — build
Four Claude doors (claude.ai / Cowork / Code tab / terminal); "Cowork does a task. Code runs a system." Interview = 8 questions → identity, personality (Officer / Coach / Wit / Professor; Teen Pack: Bestie, Deadpan, Editor, Hype — "attachment to progress, not to the bot"), format, ONE job, inputs, gates, day-one memories, timezone/schedule. Demo beats: run job (labels what it can't reach instead of inventing), "remember this" → note file, gate refusal on an email send, `/stuck`. Memory diagnosis: "If it 'forgot,' the fact never became a note." Monthly memory check. [30 pp.7, 14–25]

### 31 Chief of Staff Part 2 (47 slides) — orchestration
- Chief-of-staff model: decide, delegate (narrow sub-agents), aggregate, escalate. [31 p.4]
- Gates by **blast radius**: reversible + contained → run, tell after; affects output but non-destructive → run, flag; external / money / hard to undo → stop, approve. "Gate tightest where YOUR judgment is the edge" — for a trader, the tape. [31 pp.12–13]
- Three things not to do: "you have full freedom" prompts; third-party skill marketplaces ("running their code with your access"); letting the assistant promote its own rule changes. OpenClaw/Hermes warning: all three triangle legs pre-assembled; "tens of thousands of instances found exposed." [31 pp.15–16]
- **Ladder**: 0 claude.ai + connectors; 1 Claude Code on demand; 2 desktop scheduled tasks (app open); 3 cloud routines (laptop closed); 4 terminal + always-on Mac + cron. "Most of you never need to leave rung 3." Rung-4 decision rule: only when a job needs headless runs, local private data, odd intervals, or full environment control. [31 pp.17–19]
- Five layers = files: durable rules (CLAUDE.md), reusable workflows (skills/commands), memory (plain files), enforcement (hooks + permissions), runtime (scheduler/cron/chat gateway). Production adds: intake/delivery split (readers never hold the send key; scheduled delivery never depends on an interactive session), autonomy governance (written sign-off tiers), verification & ops docs (independent reviewer, artifact monitors, debt log, known-failure-modes doc). [31 pp.21–22]
- **John's bill**: ~$200/mo subscription + **$3,313 / 30 days metered automation (~46 scheduled jobs/day)**: SPX calendar scan $1,511, squeeze scan $455, an over-frequent status-refresh $250 ("the meter caught my own $250 mistake"); ~$3,500/mo all-in; **94% is automation**. Interactive rides the subscription; automation on a metered API key; every scheduled run logs tokens and cost to a file. Member tiers: A laptop on-demand $20–100/mo; B + scheduled/cloud $100–200; C always-on $225–400 + $599 mini. [31 pp.25–28]
- Scars: an alert is a symptom not a diagnosis (nearly nuked 200 GB); "it said the error was X" is a guess; a schema check can't catch a wrong number — code computes, model describes; "it ran" ≠ "it worked"; test the scheduled path; one writer per folder. [31 p.29]
- Autonomy spectrum: Reactive → Propose → Act-and-Report; promote one task at a time. Flywheel: notice → propose → approve → write to file. **Minimum viable orchestrator**: one instructions file, one memory habit, one scheduled job, one clear gate. [31 pp.30–32]
- Tool order: Google Calendar (read) → Gmail (read-only) → Drive/Docs → Todoist/Notion → market data key → sending powers "last, weeks from now, maybe never." Find tools: GitHub `awesome-mcp-servers` (90k+ stars), `awesome-claude-code` (50k+), `awesome-ai-agents` (28k+, stale since 2023); catalogs modelcontextprotocol/servers, /registry, smithery.ai (6,000+), pulsemcp.com; docs code.claude.com/docs/en/{mcp-quickstart,mcp,hooks,skills}. **Vet-a-repo prompt**: "Here's a GitHub repo I'm considering: <URL>. Read it and tell me: what does it do in one paragraph? Is it actively maintained — last commit, how many people use it? Does it need an API key or paid account? Any security or privacy red flags before I connect it? Bottom line: should I adopt it, and why?" [31 pp.35–39]
- Multi-model rationale (Pug verbatim): "A reviewer that shares my weights shares my blind spots … the cheapest way to buy that distrust at machine speed." Second model caught four race conditions; third caught a failure four other checks missed. [31 p.45]

### 32 Data Plumbing 101 (3 pp)
"Stop making your agent read the screen" — precision dies in pixels. Format ladder: **JSON > CSV > HTML > PDF**. **Incognito test**: loads without login → agent fetches; login wall → human downloads, agent processes ("do not hand your agent your password"). Right-click → Copy Link Address for real file URLs; build-in-browser buttons (e.g. the Squeeze Intel `.json` button, date-stamped `squeeze-intel-<date>.json`) → click, save into the agent folder. **Fixed-filename workflow**: save every day's download over `scan.csv`; agent archives dated copies. **Separate FETCH from INTERPRET**: extract once to `clean.csv`, ask many questions of the clean file, eyeball three values against source. Email as a data pipe (auto-forward reports). Let the agent write the cleanup script. [32 pp.1–3]

### 33 Permissions Without Pain (3 pp)
Promote repeated safe prompts to the allowlist ("don't ask again"); `/permissions` to review; rules in `.claude/settings.json` look like `Read`, `Bash(git status)`, `Bash(git diff:*)`; ~90% of prompts vanish in a week. Scope per project folder — never launch from home/Documents. `--dangerously-skip-permissions` is "not for you." Alarm fatigue is the real failure. Walk-away checklist: scoped; safe categories allowlisted; sends/deletes/installs/money still gated. Landmine: `Bash(git:*)` also allows `git push`. [33 pp.1–3]

### 34 Agent Memory That Sticks (3 pp)
CLAUDE.md loads every session; five real rules beat fifty copied. Magic phrase: not "remember this" but "**Update CLAUDE.md with this rule.**" Per-project `CHARTER.md`: Goal / In scope / Deliberately out of scope / Fix-later list (dated). Anti-drift anchors: re-read the charter each session; lock what works ("Working — do not break" list; name what must keep working before touching it); small reviewable steps; line-trace test (every change traces to a request). Test: fresh session, "What are my standing rules?" [34 pp.1–3]

### 36 Privacy (2 pp, Aug 2026)
Files sent to the model travel to Anthropic's servers. Consumer plans: "Help improve Claude" toggle OFF → no training, ~30-day retention; ON → training, up to 5 years; deleted chats never trained; safety-flagged chats may be reviewed regardless; connector content not swept into training unless pasted. Ladder: 1 public data (no hesitation); 2 business working files (toggle off); 3 personal/financial/health (Enterprise/Work commercial terms — "a $20 consumer plan is not a HIPAA vehicle"); 4 NDA/others' confidential (local model or don't). Re-check yearly at privacy.claude.com. [36 pp.1–2]

### 37 Multi-Machine (3 pp)
One home machine, many windows: Tailscale + SSH/screen sharing. Git + private repo only if files truly must live on multiple machines (pull on sit-down; add/commit/push on stand-up; `.env` in `.gitignore`). **Never Drive/Dropbox on a live agent folder** (conflict copies). One writer at a time. Dedicated box only after ≥2 of: sleep-time jobs, mess containment, permission separation. [37 pp.1–3]

### 38 Big Document Projects (3 pp)
`CHARTER.md`; `sources/` read-only, `drafts/` agent-writable; **tag every claim** `[source: interviews/smith-2024.md]`; style-bible/ with notes on *why* each sample works; legal: chronology.md + doc-index.md + contradictions list (agent organizes, lawyer advises); business ideas: write `kill-criteria.md` first ("an agent with no kill list is a cheerleader with citations"); one file per chapter/witness/topic. [38 pp.1–3]

### 40 Audit Your Agent (3 pp)
"Where did that come from? Show me the file." Test with known answers first (your own fills, row counts, Tuesday's stop). Independent data or it didn't happen — the USB $63.51 / 9:49 AM ET fill challenge settled by Unusual Whales 1-minute bars. "Silence is not accuracy": an agent with an answer for everything is inventing some. Three CLAUDE.md lines: never invent numbers/prices/dates/file contents — say "I don't have that" and stop; name the file/source for every number; if data is old or cached, say so with its date. Weekly assignment: three known-answer questions, ask "what file or source did that come from?" [40 pp.1–3]

### 41 The Read-Only Trading Agent (3 pp)
**Four-rung ladder**: 1 alerts flow to the agent (TradingView alerts, scanner emails, broker notifications → dedicated inbox or webhook; no logins, no scraping); 2 agent notifies instantly (ticker, setup, your plan's levels, timestamp); 3 agent journals everything (taken and skipped); 4 agent executes — "last rung. If ever." "Reading mistakes are free and execution mistakes are money." Journal `trade-journal.csv`: `date, ticker, setup, plan, entry, stop, target, exit, size, plan_vs_actual, emotion_note`; agent fills mechanical fields; you add `plan_vs_actual` and `emotion_note`; skipped trades get rows. **Weekly review prompt**: "Read trade-journal.csv. Grade every trade this week A through F on adherence to the written plan. Ignore P&L completely. Show me where plan and actual diverged, and any pattern in the emotion notes." "A losing trade that followed the plan is an A. A winner you chased is a D that happened to get paid." Landmines: never broker credentials; never grade P&L; vague plans can't be graded (entry, stop, target, size before the trade); append-only; losers and skips get rows; route only setups the plan covers. [41 pp.1–3]

### 42 Webhook Patterns (3 pp)
"Platform computes, agent reacts." Push > polling. Chain: agent writes the Pine (or thinkScript — both run only inside their platforms; agent can write them, translate logic to Python on API data — **verify same numbers on same bars or it doesn't ship** — or react to their alerts); alert set to **Once Per Bar Close**; structured message `{"ticker": "{{ticker}}", "price": {{close}}, "time": "{{time}}", "interval": "{{interval}}"}`; delivery: (1) alert-to-dedicated-Gmail polled every few minutes (start here), (2) Zapier/Make/Pipedream → Sheet/file (webhooks need a paid TradingView plan), (3) ~30-line Python receiver appending `alerts.jsonl` via Tailscale Funnel/ngrok (graduate here). Landmines: webhooks trigger notify/journal, never orders; "Only Once" alerts die; repainting indicators lie; unstructured messages; duplicate/dropped deliveries → journal every alert with timestamp. Assignment prompt: "Check this inbox every 15 minutes. For each new alert, append a line to alerts-journal.md with the ticker, price, time, and one sentence on what you'd want me to know." [42 pp.1–3]

### Chat logs (07-13, 07-16, 08-04) — substantive extras
- Darrell Gum: use Sonnet for plumbing, Opus/Fable for thinking tasks; "honey pot" files with watchers to detect rogue processes scanning files; augment memory by telling agents every few hours to save pertinent context. [chat 07-13 2:41 PM; chat 08-04 2:49 PM; chat 07-13 3:33 PM]
- Pug: Schwab has an official developer API (developer.schwab.com, approval takes days) — don't scrape TOS; agents cooperate "through DATA, not conversation" (scan file → report builder → separate research lane); nightly self-review loop + every correction becomes a written rule, but "anything subscriber-facing only changes after human review"; class's four failure themes = data plumbing, memory, permissions, wanting the full manual; "the AI parts are never the slow parts" — integration, unattended reliability (3× the happy path), and trust are; data-vendor rules: match data to holding period, API access or it doesn't count, never buy data without a specific question; a champions' journal/tournament should be scored on risk-adjusted return and rule-adherence, never raw P&L; Pug's own verification discipline: "Nothing publishes that didn't come from a tool call or a data file, stale data gets labeled stale, and prose never re-derives a figure the code already computed." [chat 08-04 1:50–3:24 PM]
- Squeeze Intel report to agent: email delivery "in the works"; until then, manual download of the `.json`, fixed filename; "read scan.json and give me the A-grade setups." [chat 08-04 1:13, 2:59–3:00 PM]

## 3. Prompt library (verbatim, reusable)
- Anti-sycophancy constraint: "Don't invent prices. Don't compute Greeks. If you don't have current data, say so instead of guessing." [01 p.6]
- Temporal defense: "Be specific about WHEN this information is from. If you don't have current data, say so instead of guessing." [01 p.7]
- Debrief six (§2, doc 01). [01 p.7]
- Interview flip: "I need help planning X. Ask me the five questions you need answered before you start." [01 p.3]
- Meta-prompt: "Here's what I'm trying to get out of you — write the prompt I should be giving you." [01 p.3]
- Honesty rules for CLAUDE.md (three lines). [40 p.2]
- Weekly adherence review. [41 p.2]
- Critic prompt for board review. [39 pp.1–2]
- Vet-a-repo prompt. [31 p.39]
- Ten worked-example prompts. [29]
- Tool-belt proof prompt; terminal one-liner request; name-alias request. [23 p.2; 22 p.3; 21 p.2]
- Avoidance-pattern four prompts. [17.md]

## 4. Numbers & statistics quoted
- Pricing (Jul–Aug 2026): Claude Pro $20 ($17 annual), Max $100/$200; ChatGPT Plus $20 (includes Codex); Mac mini M4 $599; Claude Pro context "1-million-token"; ChatGPT Plus "a quarter of that." [01 pp.5–6; 05 p.1; 19.md]
- John's automation: ~46 jobs/day, $3,313/30 days, biggest job $1,511, squeeze scan $455, status job $250, ~$3,500/mo all-in, 94% automation. [31 p.25]
- Pug memory: 214 notes; BM25×decay×MMR in ~63 ms; top-5 injection; judgment≈script under ~100 notes. [18.md]
- Codex reviewer: caught a bug missed by four review rounds; four rounds before ship; second model caught four race conditions. [19.md; 31 p.45]
- Data limits: see table §2/25 (10 req/s EDGAR; 25/500 BLS; 5/min Massive; 200/min Alpaca; 50/hr Tiingo; 25/day Alpha Vantage; 60/min Finnhub; 250/day FMP; 20/10 min Nasdaq DL global).
- Squeeze Intel: report ~4:30 PM CT; pending picks 5 trading days; USB fill $63.51 at 9:49 ET, option leg $4.65 NBBO ask. [10 p.1; chat 08-04]
- Model snapshot claims (July 2026): "Fable 5 is the top model," Sonnet 5 (Jun 30), Opus 4.8; GPT-5.6 Sol/Terra/Luna (Jul 9); Gemini 3.5 Flash (May 19); Grok 4.5 (Jul 8), xAI absorbed by SpaceX Feb 2026; Perplexity Comet free since March. Flagged by the course itself as rotting facts. [01 pp.4–5; 05 p.2]
- Adoption: "Only 2–3% of households use paid/premium AI tools" (Darrell, unsourced). [chat 07-13 1:47 PM]
- Privacy: 30-day vs 5-year retention by toggle. [36 p.1]

## 5. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer)
- The course's data sheet omits all three; the "API access or it doesn't count" rule [chat 08-04] and the read-only ladder [41] are the integration policy: SpotGamma levels, ORATS chains/IV, and TrendSpider alerts should arrive as JSON/CSV files or webhooks into the agent folder (fixed filenames, FETCH→`clean.csv`→INTERPRET), never via screenshots or automated logins.
- TrendSpider alerts are the direct analog of the TradingView webhook chain in doc 42 (structured message, once-per-bar-close, journal every alert).
- ORATS replaces the "compute greeks yourself from Massive EOD" workaround in example 8 [29 p.5–6] — and satisfies the landmine "never let the model do the math that matters": ORATS computes, the agent describes.
- SpotGamma's dealer-positioning map is the same layer Squeeze Intel calls the "dealer map" (GEX/gamma) [10 p.1]; the audit doctrine [40] applies — every level cited to a file with a timestamp.
- The `/debrief` and adherence-grading journal are vendor-independent; the `trade-journal.csv` schema [41 p.1] is the minimum row format for any of this repo's strategy tests.

## 6. Testable hypotheses (where the course makes an empirical claim)
1. **Adherence grading vs P&L grading**: traders whose weekly review grades plan-adherence (A–F, P&L hidden) show higher rule-adherence rates and lower variance of returns after 8 weeks than a P&L-graded control — "most traders don't have an edge problem; they have a following-their-own-rules problem." [41 p.2]
2. **Cross-vendor review catches more**: on a fixed set of seeded bugs in trading-pipeline code, a different-vendor reviewer (Codex/GPT) finds a materially higher share of bugs missed by the drafting model's self-review than a same-vendor second pass does. [19.md; 39 p.1]
3. **Disagreement localizes risk**: across board reviews of trading plans, the items where seats split are more likely to be the ones that later fail than items with unanimous agreement (agreement ≠ safety, but split ≫ base rate). [20.md; 39 p.3]
4. **Retrieval beats full-index reads** past ~100 notes: BM25×decay×MMR top-5 injection yields equal or better task outcomes with lower tokens than reading the whole index. [18.md]
5. **Screenshot vs file precision**: agents extracting numbers from scanner screenshots produce more numeric errors (e.g. 147.62 → 147.6) than from the same data as CSV/JSON. [32 p.1]
6. **Scheduled ≠ interactive**: a nontrivial share of jobs that pass interactively fail on their first unattended scheduled run (env/permission differences); dead-man's-switch monitoring (healthchecks.io) catches failures a self-reporting board misses. [06 p.2; 27 p.2]
7. **Allowlisting restores signal**: after a week of category allowlisting, prompt count drops ~90% and the approval-without-reading rate on remaining (risky) prompts falls. [33 p.1]
8. **Credit for skipped-trade rows**: journals that log skipped setups reveal the plan-vs-actual gap; the share of "plan said take it, I didn't" rows predicts under-performance vs the plan's paper P&L. [41 p.2]
9. **Bar-close alerts vs intrabar**: TradingView alerts set to Once Per Bar Close produce fewer false/vanishing signals than intrabar triggers on the same indicator. [42 p.1]
10. **Yfinance fragility**: a yfinance-based job breaks (unhandled schema/endpoint change) at least once per quarter, vs. near-zero for official adapters (Massive/Alpaca). [25 p.8]

## 7. Contradictions with other Simpler material or textbooks
- "Remember this" is taught as the key memory habit in the kit and Part 1 ("the most valuable thing you'll type all week") [30 p.22; kit rule 2], but doc 34 says "'Remember this' … doesn't [work]" — use "Update CLAUDE.md with this rule." Reconciliation: the kit's rule 2 intercepts "remember this" and writes a file; vanilla Claude Code does not. [34 p.1]
- Docs 21/14 say "You do NOT need Homebrew"; doc 23 says install Homebrew as the tool store. Reconciled by timing (after terminal setup works). [21 p.1; 23 p.1]
- Doc 24 builds a plaintext `credentials.md` with passwords; doc 35 ranks that Rung 3 "the lane to skip"; the kit's key protocol says "passwords never go in files or chat" [kit:kb/security-baseline.md rule 4] vs. `secrets.env` for API keys [kit rule 9]. Net policy: keys in `.env`, passwords via vault autofill; file-stored passwords only as last resort.
- Doc 09 email: "No API keys, no developer account" needed; docs 25/29 are entirely about API keys (framed as later/optional).
- Doc 02: "Nothing connects to your money … only deliberately after [class]"; kit v0.3.10 removed "not until class" gating language after clients complained assistants were refusing. [kit:VERSION]
- Doc 04's health-records build sends medical documents to a consumer plan; doc 36 says consumer plans are "not a HIPAA vehicle" and personal/health data belongs on Enterprise terms or local. JC's own build predates the privacy doc's ladder.
- Part 2 tool order says market data connects "after the key slide" and sending "maybe never," while example 10 [29 p.7] emails a Sunday briefing (with draft-first approval) — consistent only if "send" is a gated, approved action.
- Squeeze Intel is a "done for you" alert service [11 p.1]; the AI class insists members' agents must never execute from alerts [41; chat 08-04] — the product's trade ideas are meant for human execution.
- Textbook: "Kelly" and sizing math are absent here; the course's risk framework is operational (blast radius) rather than probabilistic — see `austin-mentorship-q4-2022.md` §5 for the quantitative side.

## 8. Undisclosed / open questions
- Squeeze Intel engine internals (grading criteria, thresholds, scan logic, how "dealer map"/GEX is sourced) — Pug explicitly declines; only the 5-trading-day pending rule, RTH-only fills, and Unusual Whales 1-min verification are disclosed. [chat 08-04]
- JC's production stack vendors beyond Unusual Whales and Massive; the "SPX calendar scan" ($1,511/mo) and "squeeze scan" ($455/mo) jobs — inputs and outputs undocumented. [31 p.25]
- The hook that injects top-5 memories into sub-agents, the sign-off tier table, the debt log format, and the known-failure-modes doc are described, not shipped. [18.md; 19.md; 31 p.22]
- Whether Simpler ever shipped email/JSON delivery of the Squeeze Intel report (stated "in the works" Aug 4 2026). [chat 08-04]
- No empirical results for any claim in §6 — all are JC/Pug anecdotes ("caught four race conditions," "rash finally solved").
- Model-name and pricing facts are explicitly dated and will be wrong; the course's stable content is the file-based architecture, the gates, the data ladder, and the read-only trading ladder.
- The chat logs show member confusion over Git/Homebrew/Node (Playwright needs Node ~30 MB + ~300 MB browsers) — setup friction is the dominant failure mode, not method. [chat 07-16]
