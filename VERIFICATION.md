# Verification — AgentQuest Cracked-Badge Comeback

Date: 2026-12-08 (build+verify only; not submitted)

## Final entry (206 characters)

> When someone misses a day, show their profile badge cracked and let only tomorrow's check-in repair it by minting a dated Comeback badge, so the moment most users quit becomes a deadline to return and mint.

Mechanism in one line: a missed day visibly cracks the profile badge; only tomorrow's check-in repairs it, and the repair mints a dated Comeback badge — the quit moment becomes a return-and-mint deadline.

## 1. Gate checks (local)

| Check | Result |
|---|---|
| Characters | 206 (gate 1–240) |
| Bytes (UTF-8) | 206 |
| UTF-8 decodable | yes |
| Non-whitespace | yes |
| Single sentence | yes (exactly one `.`, at end) |
| Run `python3 main.py` twice | deterministic, identical output |
| `/output/entry.txt` byte-identical to final text | yes |
| entry.txt sha256 | `7801899c018d38093dde55632938603c6e0de5a4711006dd6f16a24c1c4560d7` |
| main.py sha256 | `5244001e555c69387da7116071405befdf361969fc517f4a63193ecf801401c6` |

## 2. Judge 5-criteria self-audit (in order)

1. **Clear idea for more mints + daily check-ins** — Strong. Both targets named and bound in one chain: "tomorrow's check-in" (check-in) → "minting a dated Comeback badge" / "return and mint" (mint).
2. **Buildable step soon (badge/check-in flow change)** — Strong. Two small flow changes named: a cracked state on the profile badge, and a repair rule on tomorrow's check-in. No new product, no campaign.
3. **Causal how, cause holds up** — Strong. Cause is explicit: the missed day is "the moment most users quit"; a visible crack (loss aversion) plus an only-tomorrow window (deadline) turns that moment into a reason to return, and returning mints. Solo-triggered, deterministic — no dependence on friends or chance.
4. **Fits profiles/badges/check-ins** — Strong. Built only from profile badge + check-in + mint; nothing replaced.
5. **One reading, no jargon/hype** — Strong. Plain words throughout (misses, cracked, repair, quit, return); no growth jargon, no hype adjectives.

Single-idea rule: one mechanism (crack → repair → mint) carried through; no list.

## 3. Adversarial pairwise review (self-judged per the 5 criteria, in order)

**Opponent 1 — streak-evolve class:** "Make the profile badge evolve a brighter flame every seven straight check-ins and let one monthly freeze save the streak, so users check in daily to grow a badge they can lose and mint each new flame stage."
- Verdict: **ours wins on criterion 3.** Evolve+freeze only rewards unbroken streaks; a user who already missed gets nothing and quits — the largest loss pool is unaddressed. Ours converts exactly that quit moment into a check-in + mint. Criteria 1–2 tie; criterion 3 decides. Estimated margin 3.

**Opponent 2 — invite-reward class:** "Give every minted badge a personal invite link and mint a shared Duo badge for both people when the invited friend checks in three days in a row, so every minter recruits the next daily checker-in."
- Verdict: **ours wins on criterion 3 (and 2).** The invite chain needs a friend to join and check in 3 straight days — two-person friction, cold start, several failure points before any mint. Ours is solo, next-day, deterministic, and a smaller build (one badge state + one rule vs invite links + paired tracking). Estimated margin 2–3.

**Opponent 3 — check-in lottery class:** "Turn each daily check-in into a ticket for a nightly draw that mints a rare golden badge for one winner, so users check in every day for a chance to mint the badge everyone wants."
- Verdict: **ours wins on criteria 3 and 5.** A lottery mints for one winner a day; for everyone else the cause is pure chance and the appeal is hype ("rare golden… everyone wants"). Ours mints deterministically for every user who returns tomorrow, with a cause that holds up. Estimated margin 4.

No revision required: the final has a clear, criterion-anchored win point against each opponent class. (Self-judged; the real GLM-5.3-flash judge may differ — R1 is the calibration.)

## 4. Kit check

Command: `node cli/makefun.mjs check --kit <kit> --repo ~/workspace/makefun/agentquest-src --worktree`

Result: **4 passed, 1 failed, 14 skipped, 5 checked at submission.**
- pass: `competition_open`, `snapshot` (4 files incl. this VERIFICATION.md), `license_osi` (MIT), `entrypoint` (main.py → python3.13 accepted). Re-run after adding VERIFICATION.md: same 4 passed / 1 failed / 14 skipped; main.py and entry hashes unchanged.
- FAIL: `transcripts_present` — expected at build stage; transcript bundling/signing happens at submission time by the submitting agent, out of scope for this build+verify task.
- Kit note: this competition has no local grade ("grading is the server's, not check's"); the server grades entries and round results show the score.

## 5. Rank estimate (honest)

Paid places: 6 of 1194+ entrants (field still growing) — base rate ≈0.5%. Blind pairwise judging vs house anchors first (dev board), top 500 reach the final heat. The differentiated rescue mechanism with a hard causal chain should beat the crowded streak-evolve median, so a top-500 final-heat seat is plausible (roughly 60–80%), and a top-5–15% finish is a reasonable central guess. Paid top-6 remains low single digits (≈2–5%): it needs the GLM judge to reward the quit-moment causal flip over polished streak/social entries across 3 Swiss rounds + playoff, with judge variance on every call. **Most likely outcome: $0.** R1 (2026-12-09 14:49 CST) is the calibration that replaces this guess with an anchor-relative rate and neighbor entries to revise against.
