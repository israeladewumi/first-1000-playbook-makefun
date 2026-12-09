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
