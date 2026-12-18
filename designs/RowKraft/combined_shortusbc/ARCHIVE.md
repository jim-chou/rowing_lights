# combined_shortusbc: archived cost experiment

**Archived 2026-12-17 (user).** This board was made only to find out what a shorter USB-C board (55 x 99 mm in place of 55 x 109 mm) would save at JLCPCB. No further work: no fixes, reviews, re-quotes or ports from other boards, and the cell and enclosure fit were never checked. Its files stay where they are because the checks and the report read them there.

## What was done

- `combined_usbc` cut by 10 mm "mostly moving things up from the bottom" with `board_apply.py`: D2, D5, D8, D11 up 7 mm; D3, D6, D9, D12 and BT1 up 10 mm; R4 beside R3; the charger's VBAT, GND, PROG and CHG_A tracks rerouted. Same schematic and parts. No new DRC findings, ERC 0.
- BOM and CPL copied from `combined_usbc`, with the nine `cpl.csv` rows of the moved parts corrected (`fab/jlcpcb/`).

## Results (JLCONE, 2026-12-17, nothing saved to the cart)

Options: FR-4, 2 layers, 1.6 mm, White, LeadFree HASL, 1 oz, tented; assembled quotes Standard PCBA, both sides, 24 hours, edge rails by JLCPCB.

| | Bare 5 | Bare 10 | Assembled 5 | Assembled 10 |
|---|---|---|---|---|
| `combined_shortusbc` (99 mm) | $3.20 | $6.30 | $111.89 | $130.25 |
| `combined_usbc` (109 mm) | $8.10 | $11.20 | $117.69 | $136.85 |
| Saving | $4.90 | $4.90 | $5.80 | $6.60 |

- The whole saving is JLCPCB's special offer for boards within 100 x 100 mm (no $4.00 engineering fee); the assembly price is identical.
- Shipping UPS Express Saver (DDP) $24.82 on the bare quotes; not read again on the assembled ones.
- Full quotes: `fab/jlcpcb/quote.md`. The merged work: PRs 71 (board, bare quotes) and 72 (BOM, CPL, assembled quotes) on GitHub.

## Conclusion

About $6 off 10 assembled boards, 5 % of the price, for a board whose cell and enclosure fit are unknown. Not worth pursuing unless the enclosure is shortened for other reasons.
