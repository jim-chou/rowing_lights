# OSH Park price, RowKraft USB-C board (`combined_usbc`)

## 2026-12-13, bare boards, upload page and published prices

**Uploaded 2026-12-13 about 2 pm**, not signed in, through Claude in Chrome's file upload (the built-in browser blocks the page from reading a local file server: `net::ERR_BLOCKED_BY_CLIENT`). Stopped at "About your board", before the name and email step: nothing in the cart, nothing ordered. The page said:

- "We detected a 2 layer board of 2.17 x 4.29 inches (55.0 x 109.0mm)", read as a KiCad ZIP file.
- **"3 boards will cost $46.45"** (a cent under 9.2923 x $5).
- "Detected supported drilled slots."
- The two drill files merged; B_Paste noted as blank.
- Top and bottom previews show the copper, silkscreen and holes in their places; not compared pad by pad.

The page prices only the set of 3. The other rows below are OSH Park's published rates times the same area.

**Board:** `../jlcpcb/RowKraft_combined_usbc_gerbers.zip` (the board as committed in f27311c). Edge.Cuts bounding box 55.0 x 109.0 mm = 2.165 x 4.291 in = **9.29 square inches** (9.32 if the 0.1 mm outline line is counted).

**Rates** (oshpark.com and docs.oshpark.com/services, read 2026-12-13): 2 layer, 1.6 mm, 1 oz, purple mask, ENIG, made in the USA.

| Service | Rate | Boards | Price | A board | Ships in |
| --- | --- | --- | --- | --- | --- |
| Prototype (as shown by the upload page) | $5 a square inch for 3 | 3 | $46.45 | $15.48 | 9-12 days |
| Prototype, 4 sets | | 12 | $185.85 | $15.49 | 9-12 days |
| Super Swift | $10 a square inch for 3 | 3 | $92.92 | $30.97 | 4-5 business days |
| After Dark (black, clear mask) | $5 a square inch for 3 | 3 | $46.46 | $15.49 | 12-21 days |
| Medium run ("Bulk Order") | $1 a square inch, multiples of 10, 100 square inch minimum | 20 | $185.85 | $9.29 | 12-21 days |

- **10 boards** are 92.9 square inches, under the medium run's 100 square inch minimum. Either 20 boards ($185.85), or perhaps 10 at the $100 minimum: the docs do not say whether a smaller order can pay the minimum. Ask OSH Park, or see what the cart does.
- The home page calls the medium run "Bulk Order, 40 % price reduction"; 40 % off $5 for 3 is $1 a board-square-inch, the same rate.
- **Shipping** USPS First Class is free. **No duty** (made in Oregon). Sales tax is not known: add 8.25 % if OSH Park collects it for Texas.
- For comparison, JLCPCB's 10 bare boards of this outline: $11.20, $42.91 landed ($4.29 a board), `../../../combined/fab/quote.md`.

**Differences from the JLCPCB boards:**
- Purple mask and ENIG only (After Dark: black substrate, clear mask). No white mask, so the board reflects less of the LEDs' light.
- No assembly: every part is bought and soldered by hand.

**Not checked:**
- Design rules: OSH Park's minimums are 6 mil track and gap, 10 mil drill (smallest here 0.3 mm), 5 mil annular ring, 15 mil copper to edge. No DRC was run against them.
