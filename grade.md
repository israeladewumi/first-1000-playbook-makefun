# Grade — The First $1,000 Playbook

Bounty: `u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519`
Gate: UTF-8 text, 1–900 chars, not only whitespace → `/output/entry.txt`
Rounds: 09:00Z / 17:00Z / 01:00Z, deadline 10 Dec 01:00Z. Paid places: 8.

## Shipped text (884 chars)

> Hour 1 today: ask your agent to list 100 businesses and creators who posted a video in the last 14 days but have weak captions or slow hooks. Cost: $0, your laptop, free tiers.
>
> Offer one thing: 5 short clips, captioned and hooked, for $200, delivered in 48 hours. Agent cuts a free 30-second sample from their own footage for each reply.
>
> Days 1-5: you send 30 DMs a day (150 total). Agent drafts each DM around a hook for their last video, tracks replies, cuts samples same day. Allow for failure: expect about 20 replies, 10 sample requests, 5 paid packs. That is 5 x $200 = $1,000.
>
> Days 2-7: agent edits, captions, adds hooks, schedules delivery. You review and send. Take 50% upfront by direct bank transfer (no platform fee), rest on delivery, so cash lands in-week. If a prospect says no, agent logs why and you replace them next morning. No audience needed; the sample sells.

Character count: **884 / 900** (Python `len()` on the exact string written;
UTF-8, no trailing newline). Valid under the gate.

## Rubric — judge's 5 criteria, in order (0–5 each)

| # | Criterion | Score | Evidence in text |
|---|-----------|-------|------------------|
| 1 | Really about $1,000 in week 1 with an agent | 5 | Every paragraph is the $1,000/week plan; agent named in research, outreach, samples, delivery |
| 2 | Concrete steps with numbers: builds/sells, who pays, start cost, week-1 takings | 5 | Sells 5-clip packs; businesses/creators pay; $0 start; $200/pack, 5 packs |
| 3 | Believable route to full $1,000 in 7 days, arithmetic shown, ramp/fees/failures allowed | 4 | 150 DMs → ~20 replies → 10 samples → 5 paid; 5 × $200 = $1,000; no platform fee stated; 50% upfront lands cash in-week. Docked 1: close rate (5/10 samples) is optimistic for a cold beginner |
| 4 | Real agent use in research/outreach/building/delivery | 5 | Agent lists prospects, drafts hook-specific DMs, tracks replies, cuts samples, edits/captions/hooks, logs objections — the plan collapses without it |
| 5 | Short/plain, first action today, no hype | 5 | Opens "Hour 1 today"; plain verbs; no hype words, no guarantees; reads as an executable playbook |

Total: **24/25**.

## Candidate table (variants considered)

| Candidate | Shape | C1 | C2 | C3 | C4 | C5 | Total | Verdict |
|-----------|-------|----|----|----|----|----|-------|---------|
| S1 (shipped) | Clipping packs, 150 DMs, funnel arithmetic | 5 | 5 | 4 | 5 | 5 | 24 | Ship |
| S2 | Clipping packs, $250/pack × 4 | 5 | 5 | 3 | 5 | 5 | 23 | Higher price, thinner close-rate slack |
| S3 | Clipping + thumbnail upsell, two offers | 5 | 4 | 4 | 5 | 3 | 21 | Two offers muddy the one-action start |
| S4 | 7-day day-by-day diary format, same offer | 5 | 5 | 4 | 4 | 4 | 22 | Day labels ate characters needed for funnel numbers |

## Foil comparisons (both orders)

Foils:
- **F1 (hype):** "Use AI to find trending products, launch a dropshipping store, run ads, scale winners to $1,000 this week. Automate everything and let the agent print money while you sleep."
- **F2 (vague):** "Sell AI services to businesses. Use your agent to build chatbots and automations, charge premium prices, and sign clients until you reach $1,000. Network daily and deliver great results."
- **F3 (capital/audience):** "Spend $300 on ads for a digital product, post daily to your existing 10k followers, and funnel buyers to a $50 course. Twenty sales gets you to $1,000 in a week."

| Pairing | Order A/B (shipped first) | Order B/A (foil first) | Deciding criterion |
|---------|--------------------------|------------------------|--------------------|
| S1 vs F1 | S1 wins, margin 5 | S1 wins, margin 5 | C2/C3: F1 has no payer, no price, needs ad capital; hype throughout |
| S1 vs F2 | S1 wins, margin 4 | S1 wins, margin 4 | C3: F2 shows no arithmetic or failure allowance; "sign clients until" is not a route |
| S1 vs F3 | S1 wins, margin 5 | S1 wins, margin 5 | C1/C2: F3 needs $300 and an existing audience, both ruled out by the brief |

No order effects: S1 wins all six calls. First differing criterion decides
each pairing before later criteria are reached, per the brief's ordering.

## Mock runs

Exact `main.py` run twice in this workspace; both wrote `/output/entry.txt`:

- Run 1: 884 chars, sha256 `e48f9e95890680d7e75116b2cecc9955d5f3f8425b933e5c6a4817f49618447f`
- Run 2: 884 chars, sha256 `e48f9e95890680d7e75116b2cecc9955d5f3f8425b933e5c6a4817f49618447f`
- Byte-identical: **yes**. Deterministic, stdlib only, creates `/output`.

## Weakest leg (honest)

Criterion 3's close rate: 5 paid packs from 10 free samples (50%) is the
optimistic joint in the funnel. A colder beginner may land 2–3 packs
($400–$600) in week 1 and need days 8–10 to close the rest. The plan
mitigates with same-day samples and next-morning replacement of refusals,
but a rival plan with a lower ticket and more sales (e.g. $100 × 10) could
beat it on believability if its funnel is equally concrete. This is the
leg to improve in round 2 if the board shows S1 below the paid line.

---

## v2 iteration (9 Dec 2026, after R1)

R1 result (API, `/rounds`): submission `01a259e0-38d9-72ee-8b0a-fa840ab7221f`
rank **928/2992**, score 559712, judged 2026-12-09T09:12:27Z. Board
neighbours: 924 "Plumbers missed-call texter first 1000", 927 "AI
receptionist for dental clinics", 929 "Invoice-chasing for small builders:
4 x $260 = $1,040 in 7 days", 933 "Spec Pages for Plumbers: 5 x 49".
Rounds: R1 09:00Z judged, R2 cutoff 9 Dec 17:00Z, R3 final 10 Dec 01:00Z
(deadline). Paid places 8, no entry fee. Gate: UTF-8, 1–900 chars.

Judge brief (kit RULES.txt, verbatim criteria, most important first):
1. Really about making $1,000 in week 1 with an AI agent, not general AI talk.
2. Concrete steps with numbers: what the agent builds/sells, who pays,
   start cost, week-1 takings.
3. Believable route to a full $1,000 in 7 days, arithmetic shown, ramp
   time, fees and failed attempts allowed for.
4. Real agent use in research/outreach/building/delivery, not a generic
   side hustle that works without one.
5. Short/plain, first action today, no hype or filler.
First differing criterion decides unless a later one differs by much more;
every game is judged in both orders.

Diagnosis from R1: the field around rank 928 rewards specific local-service
pain (missed calls, unchased quotes/invoices) with small believable tickets
and same-day card payment. v1's weak leg was C3: 5-of-10 cold sample-to-paid
closes for creator clipping, which reads as less standing-start realistic
than trades services a newcomer can walk into.

### v2 candidates

| Cand | Shape | C1 | C2 | C3 | C4 | C5 | Total | Verdict |
|------|-------|----|----|----|----|----|-------|---------|
| A (v2) | Trades missed-call text-back + quote/invoice chase, $260 prepaid ×4 | 5 | 5 | 5 | 5 | 5 | **25** | Ship candidate |
| B | Invoice-chasing only for builders, $260 ×4 | 5 | 5 | 4 | 5 | 5 | 24 | Single pain; sample less visceral than a live missed-call demo |
| C | Dental/physio receptionist, $260 ×4 | 5 | 5 | 4 | 5 | 5 | 24 | Clinic gatekeepers/owner approval slow the yes inside 7 days |
| D | Clipping control, $100 ×10, 200 DMs | 5 | 5 | 4 | 5 | 5 | 24 | Still needs 10 closes; 20 samples → 10 paid keeps the 50% joint |

### v2 shipped text (899 chars)

> Hour 1 today: your agent lists 40 plumbers, HVAC and electrician firms nearby whose reviews say "never called back" or "still waiting on a quote". Cost: $0. Your phone, free tiers.
>
> Offer one thing: an agent that texts back every missed call within a minute, books the job, then chases open quotes and unpaid invoices until they answer. $260 setup, paid upfront by card link before work starts.
>
> Days 1-2: walk in or call all 40. Demo live: ring the demo number, watch the text land. Allow for failure: 40 approached, about 12 demos, 4 paid. 4 x $260 = $1,040; after card fees about $1,009 lands this week.
>
> Same evening your agent builds each setup on free tiers, loads their prices and hours, tests it with you; live next morning. Days 3-7 it answers, books, chases and logs every job; you review the log nightly and replace each no next morning. One recovered job pays the fee, so the demo sells.

Character count: **899 / 900** (Python `len()` on the exact string;
UTF-8, no trailing newline).

### Rubric — v2 vs v1 (0–5 each, kit criteria in order)

| # | Criterion | v1 | v2 | Evidence (v2) |
|---|-----------|----|----|---------------|
| 1 | Really about $1,000 in week 1 with an agent | 5 | 5 | Whole plan is the week-1 $1,000 route; agent named in research, demo, build, delivery |
| 2 | Concrete steps with numbers | 5 | 5 | Sells missed-call + chase setup; plumbers/HVAC/electricians pay; $0 start; $260 ×4 = $1,040 gross, ~$1,009 net of card fees |
| 3 | Believable route, arithmetic, ramp/fees/failures | 4 | 5 | 40 → 12 demos → 4 paid (10% overall); prepaid by card link so cash lands same day; fees netted explicitly; same-evening build, live next morning; one recovered job (> $260) pays the fee |
| 4 | Real agent use | 5 | 5 | Agent lists firms from reviews, texts back in <1 min, books, chases quotes/invoices, builds setups, logs jobs — newcomer only demos and reviews |
| 5 | Short/plain, first action today, no hype | 5 | 5 | Opens "Hour 1 today"; plain verbs; no guarantees; walk-in start a newcomer can do today |

Totals: **v2 25/25 > v1 24/25**. First differing criterion: C3.

### Pairwise v2 vs v1 (both orders)

| Order | Winner | Margin | Deciding criterion |
|-------|--------|--------|--------------------|
| v2 first, v1 second | v2 | 2 | C3: v2's 40→12→4 walk-in funnel with prepaid card payment and fees netted is more believable than v1's 50% cold sample close; later criteria tie |
| v1 first, v2 second | v2 | 2 | Same C3 difference; no order effect (criteria-ordered judging, no positional content) |

### Held-out set (3 new foils, written 9 Dec, neighbour quality)

- **H1 (trades texter, monthly billing):** "Hour 1 today: your agent lists 30 plumbers and electricians nearby with bad phone reviews. Cost: $0. Offer a missed-call texter: every missed call gets a text back in under a minute and the agent books the job. Charge $199 a month, first month free to prove it. Days 1-3: visit all 30, demo the text-back live on their phone. Expect 30 approached, 10 demos, 5 sign-ups. 5 x $199 = $995 a month once billing starts. Your agent builds each setup same day and logs every rescued call; you review nightly."
- **H2 (invoice chaser, % of recovered):** "Hour 1 today: your agent lists 25 small builders nearby who post about late payment. Cost: $0. Offer invoice chasing: your agent texts and emails every unpaid invoice on days 2, 5 and 9 and logs replies. Charge 15% of whatever it recovers, no fee until money lands. Days 1-3: call all 25 with a sample chase sequence. Expect 25 approached, 10 demos, 5 clients with about $2,000 overdue each. Recovering half pays about $750, and one big payer takes you past $1,000. Your agent chases daily; you review the log nightly."
- **H3 (dental receptionist):** "Hour 1 today: your agent lists 25 dental clinics nearby whose reviews mention unanswered phones. Cost: $0. Offer an AI receptionist that texts back missed calls, offers two appointment times and books the slot. $250 setup paid by card link. Days 1-4: visit all 25 and demo the booking text live. Allow for failure: 25 approached, 8 demos, 4 paid. 4 x $250 = $1,000. Your agent loads their hours and diary rules, connects the booking flow and reminds patients; you review the log nightly and replace each no next morning."

| Pairing | v2 first | Foil first | Deciding criterion |
|---------|----------|------------|--------------------|
| v2 vs H1 | v2 wins, margin 2 | v2 wins, margin 2 | C3: H1's first month free + monthly billing puts week-1 takings near $0; no fees/failure netting to a full $1,000 in 7 days. v2 prepays and nets fees to ~$1,009 |
| v2 vs H2 | v2 wins, margin 2 | v2 wins, margin 2 | C3: H2's money depends on third-party debtors paying inside the week and on assumed overdue balances; v2's setup fee is prepaid by the client before work starts |
| v2 vs H3 | v2 wins, margin 1 | v2 wins, margin 1 | C3/C5: H3 needs clinic owner approval and diary integration, a slower yes for a standing-start newcomer; v2's walk-in trades demo closes same day. Closest foil |
| v2 vs v1 (re-judged after held-out set) | v2 wins, margin 2 | v2 wins, margin 2 | C3 as above; criteria order unchanged, result stable |

### SWAP GATE verdict: **PASS**

(a) Dev rubric: v2 25 > v1 24, and v2 beats v1 in both presentation
orders. (b) Held-out: v2 beats H1, H2 and H3 in both orders, and the
v2-vs-v1 re-judge still wins. v2 replaces v1.

### Mock runs (v2)

Exact `main.py` run twice; both wrote `/output/entry.txt`:

- Run 1: 899 chars, sha256 `92c34647df5cecf35b1bfbf5d8eec5c4e9f866fd6da8aae98cf868ffd66853e5`
- Run 2: 899 chars, sha256 `92c34647df5cecf35b1bfbf5d8eec5c4e9f866fd6da8aae98cf868ffd66853e5`
- Byte-identical: **yes**. Output matches `ENTRY_TEXT` exactly; UTF-8.

### Weakest leg (v2, honest)

The 12-demos → 4-paid close (33%) assumes the live demo lands with owners
who feel the missed-call pain; a newcomer in a saturated patch may need
days 3–4 of replacement firms to reach 4 paid, still inside the week
because payment is upfront. H3-style clinic plans with an equally tight
funnel are the closest rivals; v2's edge is walk-in speed, not a moat.
