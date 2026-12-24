## Assembly

One board, rev B, quoted at JLCPCB on 2026-12-19 with Economic assembly, parts on the USB face (top) only. JLCPCB fits 70 parts, J4 and SW1 included; R18 was added on 2026-12-24, after the quote. It leaves off the cell holder BT1, which goes on the battery face, and everything off the board. TP1 is a bare test pad with no part.

### Finishing a board assembled by JLCPCB

| Ref | Qty | Part | Maker and part number | Source |
| --- | --- | --- | --- | --- |
| BT1 | 1 | Holder for two 18650 cells, through-hole | Keystone 1049 | [36-1049-ND](https://www.digikey.com/en/products/detail/keystone-electronics/1049/2745670) |
| Cells | 2 | 18650 cell, 3350 mAh, unprotected, 65 mm | Panasonic/Sanyo NCR18650GA | [Li-ion Wholesale](https://liionwholesale.com/products/panasonic-sanyo-ncr18650ga-flat-top-1), not sold by DigiKey; the shop named in the cost model (US, the product page d18650 uses) |
| Cable plug | 1 | JST PH 2-way housing, mates with J4 | JST PHR-2 | [455-1165-ND](https://www.digikey.com/en/products/detail/jst-sales-america-inc/PHR-2/608607) |
| Cable contacts | 2 | JST PH crimp socket, 24 to 30 AWG | JST SPH-002T-P0.5S | [455-1127-500-ND](https://www.digikey.com/en/products/detail/jst-sales-america-inc/SPH-002T-P0-5S/26213079), sold only as a strip of 500 (about $18); a ready-crimped JST PH lead avoids it |

Looked up 2026-12-23: every DigiKey row in stock. One board: BT1 $6.35 ($5.62 each at 10), cells $7.88 for two (Li-ion Wholesale's marked-down price of 2026-12-09, not checked since), housing $0.10, contacts $18.25 for the strip of 500, the smallest lot DigiKey sells ($34.75 for 1000). The cable plug and contacts are not in the repository's parts lists: they are JST's mating parts for J4. The cable itself (wire, length, the seal through the cap) and the 12 V light (Amazon B07WSBFBH8, the one measured) are not recorded beyond "soft two-wire, silicone, stranded".

- **Tools:** soldering iron, crimp tool for JST PH contacts, multimeter, a 5 V USB-C charger.
- **BT1:** set the holder on the battery face, flat, with its pins through the board, and solder the pins on the USB face. The silkscreen marks which end takes the cells' + ("+ TO THIS END"). Screws or glue for the holder are not recorded.
- **Coating:** coat the USB face round SW1 and U5, so that water cannot make a path from SW1's pad to ground and act as a press. JLCPCB's quote has conformal coating off. The coating to use is not recorded; keep it off SW1's button, J2's and J4's openings and BT1's contacts.
- **Cable:** crimp the two contacts on a soft, stranded two-wire cable and push them into the PHR-2. Pin 1 of J4 is +, marked on the board; match it to the light's + lead. Leave enough slack for the cap's two turns.
- **Cells:** fit two cells of the same type, within 0.1 V of each other, + towards the marked end. The holder is not keyed: check each cell's direction before fitting the second, since a reversed cell beside a good one is outside its protector's rating.
- **Wake-up:** the chip is locked when cells are first fitted. Plug in the USB-C charger once. The four yellow gauge LEDs light while charging. Unplug before switching on: with a charger in, the output stays at 5 V.
- **First power-up:** plug in the light and press SW1 once. J4 should give 11.6 to 12.4 V; the measured light draws 0.25 A at 12 V. A load under about 60 mA is turned off after 16 seconds, so test with the light or another load above that. Press again: the output turns off.
- **Then** run the bench tests in the design notes ("Not proven"): getting 12 V every time, hours at 0.25 A, staying off after the second press, and charging. Expected off current: about 87 uA typical, 357 uA at most (U1 and U5 from their datasheets).

### Assembling a bare board

All parts go on the USB face except BT1. The cells and the cable parts are in the table above.

| Ref | Qty | Part | Maker and part number | Source |
| --- | --- | --- | --- | --- |
| BT1 | 1 | Holder for two 18650 cells, through-hole | Keystone 1049 | [36-1049-ND](https://www.digikey.com/en/products/detail/keystone-electronics/1049/2745670) |
| C1 C3 C28 | 3 | 10uF 25V X5R 0805 | Murata GRM21BR61E106KA73L | [490-5523-1-ND](https://www.digikey.com/en/products/detail/murata-electronics/GRM21BR61E106KA73L/2334874), equivalent: the schematic's Samsung CL21A106KAYNNNE is out of stock at DigiKey |
| C2 C12 C21 C23 C26 | 5 | 2.2uF 50V 0805 | Samsung CL21B225KBYNNWE (X7R) | [1276-CL21B225KBYNNWECT-ND](https://www.digikey.com/en/products/detail/samsung-electro-mechanics/CL21B225KBYNNWE/16572741), equivalent: the schematic's X5R CL21A225KBQNNNE is sold only on reels of 10,000, none in stock |
| C4 C27 | 2 | 1uF 50V X7R 0805 | KEMET C0805C105K5RACTU | [399-C0805C105K5RACTUCT-ND](https://www.digikey.com/en/products/detail/kemet/C0805C105K5RACTU/3317615), equivalent: Samsung CL21B105KBFNNNE is out of stock |
| C5 C7 C8 C11 C18 C19 C20 C22 C24 C25 C29 | 11 | 100nF 50V X7R 0805 | YAGEO CC0805KRX7R9BB104 | [311-1140-1-ND](https://www.digikey.com/en/products/detail/yageo/CC0805KRX7R9BB104/302874) |
| C6 C9 C10 | 3 | 22uF 16V X5R 0805 | Murata GRM219R61C226ME15K (equivalent, not yet built; the board was designed for Samsung CL21A226MAQNNNE, 25 V) | [490-GRM219R61C226ME15KCT-ND](https://www.digikey.com/en/products/detail/murata-electronics/GRM219R61C226ME15K/11618740); no 22uF 25V 0805 was in stock at DigiKey or Mouser on 2026-12-19 |
| C13 C14 C15 C16 | 4 | 22uF 25V X5R 1206 | Taiyo Yuden TMK316BBJ226ML-T (20%), in place of the schematic's Samsung CL31A226KAHNNNE (10%), which DigiKey had none of on 2026-12-23 (61 weeks) | [587-3246-1-ND](https://www.digikey.com/en/products/detail/taiyo-yuden/TMK316BBJ226ML-T/3660084) |
| C17 | 1 | 10nF 50V X7R 0805 | Samsung CL21B103KBANNNC | [1276-1015-1-ND](https://www.digikey.com/en/products/detail/samsung-electro-mechanics/CL21B103KBANNNC/3886673) |
| D1 D26 | 2 | Schottky diode, 5 A 40 V, SMA | Comchip CDBA540-HF | [641-1707-1-ND](https://www.digikey.com/en/products/detail/comchip-technology/CDBA540-HF/5226175), equivalent of JLCPCB's MDD SS54 (the alternative in bom.csv) |
| D2 D3 D4 D5 | 4 | Yellow LED 0805 | Lite-On LTST-C170KSKT | [160-1416-1-ND](https://www.digikey.com/en/products/detail/liteon/LTST-C170KSKT/386781), equivalent of JLCPCB's KENTO KT-0805Y, not yet built |
| D55 | 1 | TVS diode, 5 V one-way, SMA | Littelfuse SMAJ5.0A | [SMAJ5.0ALFCT-ND](https://www.digikey.com/en/products/detail/littelfuse-inc/SMAJ5-0A/762250), same type as JLCPCB's part, another maker |
| F1 F2 | 2 | 2 A resettable fuse, 16 V, 1812 | Bel Fuse 0ZCG0200AF2B | [5923-0ZCG0200AF2BCT-ND](https://www.digikey.com/en/products/detail/bel-fuse-inc/0ZCG0200AF2B/6210545), equivalent of JLCPCB's LUTE 1812L200/16GR |
| J2 | 1 | USB-C socket, 6-pin power only | GCT USB4125-GF-A-0190 | [2073-USB4125-GF-A-0190CT-ND](https://www.digikey.com/en/products/detail/gct/USB4125-GF-A-0190/14559038) |
| J4 | 1 | JST PH 2-pin side-entry socket, through-hole | JST S2B-PH-K-S | [455-1719-ND](https://www.digikey.com/en/products/detail/jst-sales-america-inc/S2B-PH-K-S/926626) |
| L1 | 1 | 2.2 uH molded inductor, 7 x 6.6 mm, 9.3 A | Sumida 0630CDMCCDS-2R2MC (equivalent, not yet built; the board was designed for Changjiang FXL0630-2R2-M) | [308-2464-1-ND](https://www.digikey.com/en/products/detail/sumida-america-inc/0630CDMCCDS-2R2MC/5812456) |
| Q1 | 1 | P-channel MOSFET, 30 V 4 A, SOT-23 | Alpha & Omega AO3401A | [785-1001-1-ND](https://www.digikey.com/en/products/detail/alpha-omega-semiconductor-inc/AO3401A/1855773) |
| Q2 | 1 | N-channel MOSFET, 20 V, SOT-523 | Diodes DMG1012T-7 | [DMG1012T-7DICT-ND](https://www.digikey.com/en/products/detail/diodes-incorporated/DMG1012T-7/2174582) |
| R1 | 1 | 2.2 ohm 1% 0805 | Stackpole RMCF0805FT2R20 | [RMCF0805FT2R20CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT2R20/1760344), equivalent of UNI-ROYAL 0805W8F220KT5E |
| R2 | 1 | 0.33 ohm 1% 1 W 2512 | Vishay Dale WSL2512R3300FEA | [WSLG-.33CT-ND](https://www.digikey.com/en/products/detail/vishay-dale/WSL2512R3300FEA/712579), equivalent of UNI-ROYAL 25121WF330LT4E |
| R3 R14 R18 | 3 | 10k 1% 0805 | Stackpole RMCF0805FT10K0 | [RMCF0805FT10K0CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT10K0/1760676) |
| R4 R5 R6 | 3 | 5.1k 1% 0805 | Stackpole RMCF0805FT5K10 | [RMCF0805FT5K10CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT5K10/1760394) |
| R7 | 1 | 15k 1% 0805 | Stackpole RMCF0805FT15K0 | [RMCF0805FT15K0CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT15K0/1760487) |
| R8 R11 | 2 | 100 ohm 1% 0805 | Stackpole RMCF0805FT100R | [RMCF0805FT100RCT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT100R/1760711) |
| R9 R10 | 2 | 470 ohm 1% 0805 | Stackpole RMCF0805FT470R | [RMCF0805FT470RCT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT470R/1760300) |
| R12 | 1 | 24k 1% 0805 (sets 12 V) | Stackpole RMCF0805FT24K0 | [RMCF0805FT24K0CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT24K0/1760183) |
| R13 | 1 | 75k 1% 0805 | Stackpole RMCF0805FT75K0 | [RMCF0805FT75K0CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT75K0/1760535) |
| R15 | 1 | 1M 1% 0805 | Stackpole RMCF0805FT1M00 | [RMCF0805FT1M00CT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT1M00/1760080) |
| R16 R17 | 2 | 100k 1% 0805 | Stackpole RMCF0805FT100K | [RMCF0805FT100KCT-ND](https://www.digikey.com/en/products/detail/stackpole-electronics-inc/RMCF0805FT100K/1760712) |
| SW1 | 1 | Push button, IP67, 7.7 mm tall | C&K KSC641J LFS | [108-KSC641JLFSCT-ND](https://www.digikey.com/en/products/detail/littelfuse-c-k/KSC641J-LFS/1003852) |
| TH1 | 1 | NTC 10k B3380 1% 0603 | Murata NCP18XH103F03RB | [490-4800-1-ND](https://www.digikey.com/en/products/detail/murata-electronics/NCP18XH103F03RB/1644665), marked "not for new designs" |
| U1 | 1 | IP5356M power-bank chip, QFN-40 6 x 6 mm | Injoinic IP5356M_LBZ_CB | [C46550232](https://www.lcsc.com/product-detail/C46550232.html), LCSC: not sold by DigiKey (no US source found: not at DigiKey, and no US distributor listing found) |
| U2 U3 | 2 | XB5352A cell protector, SOT-23-5 | XySemi XB5352A | [C154943](https://www.lcsc.com/product-detail/C154943.html), LCSC: not sold by DigiKey (no US source found: not at DigiKey, and no US distributor listing found) |
| U4 | 1 | CH224A USB PD trigger, ESSOP-10 | WCH CH224A | [C42459160](https://www.lcsc.com/product-detail/C42459160.html), LCSC: not sold by DigiKey (no US source found: not at DigiKey, and no US distributor listing found) |
| U5 | 1 | MAX16054 push-on, push-off latch, TSOT-23-6 | Analog Devices MAX16054AZT+T | [MAX16054AZT+TCT-ND](https://www.digikey.com/en/products/detail/analog-devices-inc-maxim-integrated/MAX16054AZT-T/1938114) |
| U6 | 1 | SY6280AAC load switch, SOT-23-5 | Silergy SY6280AAC | [C55136](https://www.lcsc.com/product-detail/C55136.html), LCSC: DigiKey lists it only from Olimex, none in stock (no US source found; a pin-compatible US-stocked load switch was not checked) |
| U7 | 1 | TLV431 1.24 V shunt regulator, SOT-23 | onsemi TLV431ASN1T1G | [TLV431ASN1T1GOSCT-ND](https://www.digikey.com/en/products/detail/onsemi/TLV431ASN1T1G/921701) |

Looked up again 2026-12-21: every DigiKey row in stock (the Sumida inductor 61,429); the Murata capacitor is ordered as ...ME15K, 4,328 in stock, because ...ME15L, listed with the same values and size, was down to 4. The five chips still from LCSC (U1, U2, U3, U4, U6) have no US source; they are in stock in the local copy of JLCPCB's parts list, not checked on LCSC. One board at quantity-1 prices: about $29.70 at DigiKey (U5 alone is $4.72, BT1 $6.35, C6 C9 C10 $1.02, L1 $0.72) plus under $2.16 for the five LCSC chips, so about $32 before shipping, the cells and the cable parts. Looked up again 2026-12-23: DigiKey had none of the Samsung CL31A226KAHNNNE for C13-C16 (61 weeks), so the table names Taiyo Yuden's TMK316BBJ226ML-T (731,967 in stock, $0.42), an equivalent not yet built; TH1's Murata part is marked "not for new designs", with 150,150 in stock; every other DigiKey row was active and in stock, and the DigiKey total for one board is $29.57.

The two equivalents are not yet built. C6, C9 and C10 sit on VBAT, which never exceeds 4.2 V, so the 16 V rating is enough. Under DC bias each 22 uF Murata keeps about 9.9 uF at 4.2 V (13.4 uF at 3.0 V), against 11.5 uF for the Samsung part, from the makers' typical curves. That is enough, as is the Samsung: the IP5356M's datasheet states no minimum, its reference circuit has the same three 22 uF 16 V 0805, and the ripple on VBAT is calculated at 0.2 V peak to peak at worst (not measured; working in designs/powerOnly/sim/README.md). The Sumida inductor has the same value, a 15 mOhm maximum resistance and 10.5 A guaranteed saturation, 12.3 A typical (Sumida datasheet of 2025-05-13), against a simulated peak of 4.2 A at the 0.4 A limit. Its 9.3 A heating rating is a little under the Changjiang part's 9.5 A, and its recommended land pattern is the same as the board's pads (two pads 3.5 mm high, 3.7 mm apart, 8.4 mm overall). At its largest (7.3 x 6.8 x 3.0 mm) it stays 0.5 mm clear of the nearest part, C5.

- **Tools:** fine-tip iron, hot-air station or hot plate, solder paste, flux, tweezers, magnifier. A paste stencil was quoted with JLCPCB's assembly ($1.55); one for a bare board has not been quoted.
- **U1 first:** QFN-40 at 0.5 mm pitch with a 4.6 mm pad underneath. It cannot be done with an iron alone: paste on the pads and the centre pad, place it by the pin-1 mark, and reflow with hot air or a hot plate. Check the pins for bridges with the magnifier and clear them with flux and the iron.
- **U4 next:** 1 mm pitch, with a pad underneath: paste and hot air as for U1.
- **Then the small parts:** Q2 (SOT-523, the smallest), U5, U2, U3, U6, U7 and Q1, each by its pin-1 mark; then TH1 (0603), the 0805 resistors and capacitors, the 1206 capacitors and R2.
- **Polarized parts:** D1, D26 and D55 by the cathode band; D2 to D5 by their marks. All four gauge LEDs sit the same way round, each cathode on pad 1 at the footprint's mark: the tracks, not the parts, make the two back-to-back pairs.
- **Then the larger parts:** F1, F2 and L1 (not polarized), then J2 (its pins and its through-hole tabs), SW1 and J4 (through-hole, pin 1 is +).
- **BT1 last,** on the battery face, soldered from the USB face. Coat round SW1 and U5 as above.
- **Checks before cells:** look for bridges at U1, U4 and the USB-C socket, and measure that VBUS, the cell nets and J4's + are not shorted to ground. The expected resistances are not recorded.
- **First power-up:** as above: cells by the + mark, a charger once to wake U1, then SW1 and 11.6 to 12.4 V at J4 under a load above about 60 mA.
