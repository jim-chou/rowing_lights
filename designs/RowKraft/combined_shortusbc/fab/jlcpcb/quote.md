# JLCPCB quotes, RowKraft USB-C board shortened to 99 mm (`combined_shortusbc`)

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
