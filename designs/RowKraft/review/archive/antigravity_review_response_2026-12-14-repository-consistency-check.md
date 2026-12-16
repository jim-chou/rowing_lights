> Archived from [`antigravity_review_response.md`](../antigravity_review_response.md) by `common/rotate_reviews.py`. Contents table and newer reviews are there.

<a id="2026-12-14-repository-consistency-check"></a>

## 2026-12-14: Repository consistency check (AG-52 to AG-73)

> **Note (2026-12-14, added by Claude):** this review covered more than one design. Since 2026-12-14 reviews are kept with each design, so this is the part on RowKraft: AG-56, AG-63, AG-64, AG-65, AG-66, AG-69, AG-72. AG-66 is about files that belong to no design and is in every design's copy; a finding that names two designs is in both. The other parts: [d18650](../../../d18650/review/archive/antigravity_review_response_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check), [preliminary](../../../preliminary/review/antigravity_review_response.md#2026-12-14-repository-consistency-check), [updatedSimple](../../../updatedSimple/review/archive/antigravity_review_response_2026-12-14-repository-consistency-check.md#2026-12-14-repository-consistency-check). Nothing else was changed; the undivided text is in `common/outside_reviews_backup_2026-12-14/`.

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
| AG-56 RowKraft `combined_usbc` said to have no gerbers or quote | **Right** | Its gerbers, BOM, CPL and $134.69 quote (RX-16) and the OSH Park price (RX-17) are committed. Two details: "five builds" is not clearly wrong (four `builds` plus the JLCPCB list), and the switch field is `push_button`, whose manufacturer should be C&K, not E-Switch | Fixed |
| AG-63 RowKraft sourcing note: "R1 and R2 33 ohm" | **Right** | R1 is 47 ohm in the same file's tables and the BOM | Fixed in the Markdown. `Parts Sourcing.pdf` still has the old line: no script in the repository builds it (it was printed from custom HTML), and the report's styles would change its layout |
| AG-64 RowKraft README and BOM notes: 27 ohm R1, old currents, retired scripts, the push build | **Right** | All five checked. The R1 row's "Was 27 ohm ... (RX-7)" history and the dated change log stay | Fixed |
| AG-65 RowKraft `board.json` and `REVIEWS.md`: "not quoted", "KiCad 7, autorouted" | **Partly right** | "Not quoted" and the design row are out of date. `board.json`'s same line already recorded the KiCad 10 conversion and the traced copper, so that part does not hold | Fixed |
| AG-66 Top-level README: two designs, the only laid-out boards, dates, packages | **Right** | Four designs; more laid-out boards (seven with the bow/stern one); `ai_human_review.md` runs to Dec 13; `requirements.txt` has six direct packages | Fixed |
| AG-69 updatedSimple run-time and candela rounding | **Partly right** | 5.3 and 10.8 h against 5.4 and 10.9 h in the results: right. 17.5 cd is the `--search` figure (coarser step), and 7.3 against 7.4 h comes from two models with different steps: not errors | The hours fixed |
| AG-72 A dated path, two index omissions, a count | **Partly right** | Three of four right. The `assemblyRequired` path in the dated 2026-12-12 review was right when written and stays | Fixed, the dated review left |

### Prompt

The user's request:

```text
have ag run consistency check on repo
```
