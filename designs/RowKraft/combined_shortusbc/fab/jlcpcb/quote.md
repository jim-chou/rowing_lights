# JLCPCB quotes, RowKraft USB-C board shortened to 99 mm (`combined_shortusbc`)

## 2026-12-17 19:00, assembled boards, 5 and 10, compared with `combined_usbc`

JLCONE desktop app, signed in. The gerbers, `bom.csv` and `cpl.csv` as committed here (BOM and CPL made from `combined_usbc`'s, with the nine rows of the moved parts and R4 corrected in `cpl.csv`). **Nothing saved to the cart.**

**Options:** FR-4, 2 layers, 1.6 mm, White, LeadFree HASL, 1 oz, tented; PCBA Standard (JLCONE defaults to Economic), both sides, edge rails added by JLCPCB, build time 24 hours (PCBA only, $0). 12 BOM lines; J2 (C5246813) shows quantity 0 after matching and has to be ticked by hand, as on the 2026-12-14 quote. The placement preview of the short board shows the moved D2, D3, D5, D6, D8, D9, D11, D12 and R4 on their pads.

| Board | Qty | PCB | Standard PCBA | **Total** (no shipping) |
| --- | --- | --- | --- | --- |
| `combined_shortusbc` | 5 | $3.30 (special offer $2.00, finish $1.30) | $108.59 | **$111.89** |
| `combined_shortusbc` | 10 | $6.40 (special offer $5.00, finish $1.40) | $123.85 | **$130.25** |
| `combined_usbc` | 5 | $9.10 (engineering $4.00, board $3.80, finish $1.30) | $108.59 | **$117.69** |
| `combined_usbc` | 10 | $13.00 (engineering $4.00, board $7.50, finish $1.50) | $123.85 | **$136.85** |

- The assembly price is identical for the two boards (setup $51.50, stencil $8.27, fixture $16.54; components $17.77 at 5 and $29.54 at 10). Only the bare-board part differs: **the short board is $5.80 cheaper for 5 and $6.60 cheaper for 10**, all of it from the special offer for boards within 100 x 100 mm.
- Shipping UPS Express Saver (DDP) $24.82 on the bare boards; not read again on the assembled quotes. The `combined_usbc` 10-board total agrees with the 2026-12-14 quote ($136.96) within $0.11.

## 2026-12-17 17:45, bare boards, 5 and 10, compared with `combined_usbc`

JLCONE desktop app, signed in. Gerbers plotted from the board as installed on branch `rowkraft-shortusbc` with `fab_outputs.py`'s options (the board prints no commit stamp, so they match a run on the committed files). JLCPCB read them as 2 layers, **55 x 99 mm**. Bare boards only: no assembly. **Nothing saved to the cart.**

**Options:** FR-4, 2 layers, Single PCB, 1.6 mm, White mask (silkscreen turns black), LeadFree HASL, 1 oz, tented vias, everything else default. JLCONE now defaults the finish to OSP; LeadFree HASL was chosen to match the earlier quotes.

| Board | Size | Qty | Board / special offer | Engineering fee | Surface finish | **Total** | Each |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `combined_shortusbc` | 55 x 99 | 5 | $2.00 special offer | — | $1.20 | **$3.20** | $0.64 |
| `combined_shortusbc` | 55 x 99 | 10 | $5.00 special offer | — | $1.30 | **$6.30** | $0.63 |
| `combined_usbc` | 55 x 109 | 5 | $2.90 | $4.00 | $1.20 | **$8.10** | $1.62 |
| `combined_usbc` | 55 x 109 | 10 | $5.80 | $4.00 | $1.40 | **$11.20** | $1.12 |

- The short board fits JLCPCB's 100 x 100 mm special offer, which drops the $4.00 engineering fee: **$4.90 less for 5, $4.90 less for 10**.
- Shipping is the same for both: UPS Express Saver (DDP) $24.82, 0.22 kg, 2–4 business days. Build time 3 days.
- The `combined_usbc` figures are in its own `quote.md` too.
