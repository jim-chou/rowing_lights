> Archived from [`antigravity_review_response.md`](../antigravity_review_response.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on updatedSimple: AG-52, AG-54, AG-55, AG-57, AG-58, AG-59, AG-66, AG-69, AG-70, AG-71. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [d18650](../../../d18650/review/archive/antigravity_review_response_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check), [preliminary](../../../preliminary/review/antigravity_review_response.md#2026-12-14-repository-consistency-check), [RowKraft](../../../RowKraft/review/archive/antigravity_review_response_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

Claude's check of the 22 findings (AG-52 to AG-73) in [Antigravity's review](antigravity_review_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check), made on 2026-12-14 against `5504b6b`, ten commits after the reviewed `06723eb`. Every cited file was opened and every quoted value read again; the cost crossovers were recomputed with `report/cost_model.py`'s own functions, and DRC was run on copies of both updatedSimple boards. Nothing was measured on hardware.

### Summary

- **No finding was wrong, and none changed a board.** 13 are right and 9 partly right: the mismatch is real in each, but in the partly right ones a figure, a citation or a suggested fix is off, or one of several sub-claims is a dated record that should stay.
- **What they are:** text left behind by later changes. updatedSimple moved fastest (charger, fuse, LED placement, the mode jumper, a new board) and has the most: its `REVIEWS.md` still described the IP2312U charger, and `designs/README.md` labelled the two IP2312U quotes as TP4056 ones. The others: d18650's cost chart and summary still quoted crossovers and per-boat costs from before the 35 % duty; RowKraft's notes still had the 27 ohm R1 and the dropped push-button build; the top-level README still said there were two designs.
- **One root cause found:** `report/cost_model.py` checked and rewrote a chart's rows but not its title or markers, and its preliminary text template called Option B "cheapest" from the boat count where it only beats RowKraft. Both fixed in the script.
- **The red LED polarity (AG-52) is right the way updatedSimple has it;** the d18650 note that disagreed had not read the datasheet. JLCPCB's preview of the bow/stern board showed the anode on the large pad. What is still unchecked is the inner column of reds on `bow_smt` (D20 to D25, rotation 0), which no preview has shown yet.
- **What it missed:** the new bow/stern board (`bowstern_smt`, $158.17) was absent from `designs/README.md`, and updatedSimple's `REVIEWS.md` had no row for the TP4056 change at all. It ran before that board was merged, so only the second counts.

### Findings

| Finding | Verdict | Analysis | Action |
| --- | --- | --- | --- |
| AG-52 Red LED C17189008: footprint polarity contradicts between updatedSimple and d18650 | **Partly right** | The contradiction is real: `d18650/review/led_requirements_2026-12-13.md` says the footprint would change to the plain one, and says its datasheet was not read. But the risk is the other way round from the review's: updatedSimple's `LED_PLCC_2835_REV` is the one the evidence supports, since JLCPCB's preview of the bow/stern board showed "+" on the large pad. Not previewed: `bow_smt`'s inner reds D20 to D25 at rotation 0 | Dated note in the d18650 file; the D20 to D25 preview check stays open in updatedSimple's README |
| AG-54 `designs/README.md` calls the IP2312U quotes TP4056 quotes | **Right** | $169.40 and $144.93 are the 14:10 and 14:25 quotes with the IP2312U; the TP4056 through-hole board was quoted at $150.84 (22:55) and the surface-mount one not since | Fixed |
| AG-55 updatedSimple `REVIEWS.md` describes the old charger and review state | **Right** | "UR- none yet" above UR-1 to UR-5; the IP2312U at 1.35 A and MF-R250 in the design row and UX-7; the change log stops at `bec306d`. Also missed by the review: no UX row records the TP4056 change, and UX-2 still reads IP2312U, Done | Fixed |
| AG-57 `bow_smt` re-quote estimate and brightness ratios out of date | **Partly right** | The text ("$20 cheaper", "about $130", "about half ... 40 %") is out of date, and 17 lines and 44 parts is right. Its own estimate of about $164 is not: the reds' real price on the bow/stern quote is about $19 a board-set above the old ones, not $27.50, which puts the board at about $155 for 10, a little more than the through-hole board | Fixed, with about $155, not re-quoted |
| AG-58 TP4056 quote contradicted in four places | **Partly right** | `design.json`, `board.json` and the README still said the TP4056 build was unquoted and U1 unpreviewed: out of date. The "about $35.00" is not: it sits in the dated OSH Park estimate built on the MCP73831 list. The 20.8 for 21.1 cd green is a real slip, wrong when written | Fixed, the $35.00 left as it is |
| AG-59 DRC count 6 against 8; MF-R250 in `board.json` | **Right** | DRC on copies: 8 `pth_inside_courtyard` errors on the through-hole board (6 under J1, plus D13's two leads), 6 on the surface-mount one. The BOM has the MF-R185 | Fixed |
| AG-66 Top-level README: two designs, the only laid-out boards, dates, packages | **Right** | Four designs; more laid-out boards (seven with the bow/stern one); `ai_human_review.md` runs to Dec 13; `requirements.txt` has six direct packages | Fixed |
| AG-69 updatedSimple run-time and candela rounding | **Partly right** | 5.3 and 10.8 h against 5.4 and 10.9 h in the results: right. 17.5 cd is the `--search` figure (coarser step), and 7.3 against 7.4 h comes from two models with different steps: not errors | The hours fixed |
| AG-70 Fuse note: "not checked against D7 and D27" | **Right** | Both are about 40 mm away since the LEDs moved. Its neighbours are D26 and the holder; J2, which the review names, is 23 mm away | Fixed |
| AG-71 `runtime_model.py` docstring and fuse comment | **Partly right** | Both out of date. Its surface-mount fuse number is wrong: C18198340, not C3755779 | Fixed |

### Prompt

The user's request:

```text
have ag run consistency check on repo
```
