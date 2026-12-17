# Netlist: RowKraft Beacon bow light - reverse engineered (rev A (c.2012 board))

Generated from `RowKraft.kicad_sch` by `common/fab/netlist_md.py`. Do not edit by hand: change the schematic, then rerun the script. `--check` fails if this file is out of date.

Net names are as KiCad gives them, without the leading `/` of local labels. A pin is written `REF.PIN` and, where the symbol names it, `REF.PIN (NAME)`. Auto-named nets (`Net-(...)`) are wired connections with no label.

36 parts, 17 nets.

## Parts

- **BT1** · 603450 LiPo 1000mAh +PCM · `RowKraft:LiPo_603450_WirePads`
  - pins: 1 + → VBAT; 2 - → GND
- **C1** · 10uF 25V · `Capacitor_THT:CP_Radial_D5.0mm_P2.50mm`
  - pins: 1 → VBUS; 2 → GND
- **C2** · 10uF 25V · `Capacitor_THT:CP_Radial_D5.0mm_P2.50mm`
  - pins: 1 → VBAT; 2 → GND
- **D1** · Green straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → GRN_A
- **D2** · Green straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → GRN_A
- **D3** · Green straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → GRN_A
- **D4** · Green straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → GRN_A
- **D5** · Green straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → GRN_A
- **D6** · Green straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → GRN_A
- **D7** · Red oval · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D8** · Red oval · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D9** · Red oval · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D10** · Red oval · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D11** · Red oval · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D12** · Red oval · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D13** · Yellow 3mm, charging · `LED_THT:LED_D3.0mm`
  - pins: 1 K → STAT; 2 A → CHG_A
- **D14** · SS54 · LCSC C22452 · MPN SS54 · Manufacturer MDD(Microdiode Semiconductor) · `Diode_SMD:D_SMA`
  - Schottky diode 5 A 40 V: J2's VBUS into the common VBUS
  - pins: 1 K → VBUS; 2 A → VBUS_J2
- **D15** · SS54 · LCSC C22452 · MPN SS54 · Manufacturer MDD(Microdiode Semiconductor) · `Diode_SMD:D_SMA`
  - Schottky diode 5 A 40 V: J3's VBUS into the common VBUS
  - pins: 1 K → VBUS; 2 A → VBUS_J3
- **D16** · SS54 · LCSC C22452 · MPN SS54 · Manufacturer MDD(Microdiode Semiconductor) · `Diode_SMD:D_SMA`
  - Schottky diode 5 A 40 V: J1's VBUS into the common VBUS
  - pins: 1 K → VBUS; 2 A → VBUS_J1
- **D17** · White LED 3W, stern · MPN 10DGL-DZ-3W-WH · Manufacturer Chanzon · `RowKraft:LED_3W_Emitter_WideLeadPads` · DNP
  - Optional stern light: one 3 W white LED emitter on the USB face. Polarity and lead positions not confirmed: measure before soldering
  - pins: 1 K → GND; 2 A → STERN_A; 3 PAD → not connected
- **J1** · USB-B · LCSC C3197714 · MPN 897-43-004-90-000000 · Manufacturer Mill-Max · `Connector_USB:USB_B_OST_USB-B1HSxx_Horizontal`
  - pins: 1 VBUS → VBUS_J1; 2 D- → not connected; 3 D+ → not connected; 4 GND → GND; 5 Shield → GND
- **J2** · USB-C · LCSC C5246813 · MPN USB4125-GF-A-0190 · Manufacturer GCT · `Connector_USB:USB_C_Receptacle_GCT_USB4125-xx-x-0190_6P_TopMnt_Horizontal`
  - pins: A5 CC1 → CC1; A9 VBUS → VBUS_J2; A12 GND → GND; B5 CC2 → CC2; B9 VBUS → VBUS_J2; B12 GND → GND; SH SHIELD → GND
- **J3** · USB-C, spare · LCSC C5246813 · MPN USB4125-GF-A-0190 · Manufacturer GCT · `Connector_USB:USB_C_Receptacle_GCT_USB4125-xx-x-0190_6P_TopMnt_Horizontal`
  - pins: A5 CC1 → CC1_J3; A9 VBUS → VBUS_J3; A12 GND → GND; B5 CC2 → CC2_J3; B9 VBUS → VBUS_J3; B12 GND → GND; SH SHIELD → GND
- **R1** · 47R · `Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal`
  - pins: 1 → VSW; 2 → GRN_A
- **R2** · 33R · `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal`
  - pins: 1 → VSW; 2 → RED_A
- **R3** · 3k3 · `Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal`
  - pins: 1 → VBUS; 2 → CHG_A
- **R4** · 2k0 · `Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal`
  - pins: 1 → PROG; 2 → GND
- **R5** · 5.1k · LCSC C27834 · MPN 0805W8F5101T5E · Manufacturer UNI-ROYAL(Uniroyal Elec) · `Resistor_SMD:R_0805_2012Metric`
  - Resistor
  - pins: 1 → CC1; 2 → GND
- **R6** · 5.1k · LCSC C27834 · MPN 0805W8F5101T5E · Manufacturer UNI-ROYAL(Uniroyal Elec) · `Resistor_SMD:R_0805_2012Metric`
  - Resistor
  - pins: 1 → CC2; 2 → GND
- **R7** · 5.1k · LCSC C27834 · MPN 0805W8F5101T5E · Manufacturer UNI-ROYAL(Uniroyal Elec) · `Resistor_SMD:R_0805_2012Metric`
  - Resistor
  - pins: 1 → CC1_J3; 2 → GND
- **R8** · 5.1k · LCSC C27834 · MPN 0805W8F5101T5E · Manufacturer UNI-ROYAL(Uniroyal Elec) · `Resistor_SMD:R_0805_2012Metric`
  - Resistor
  - pins: 1 → CC2_J3; 2 → GND
- **R9** · 5.1k · LCSC C27834 · MPN 0805W8F5101T5E · Manufacturer UNI-ROYAL(Uniroyal Elec) · `Resistor_SMD:R_0805_2012Metric`
  - Resistor
  - pins: 1 → VBUS_J2; 2 → GND
- **R10** · 5.1k · LCSC C27834 · MPN 0805W8F5101T5E · Manufacturer UNI-ROYAL(Uniroyal Elec) · `Resistor_SMD:R_0805_2012Metric`
  - Resistor
  - pins: 1 → VBUS_J3; 2 → GND
- **R11** · 8R25 · MPN MF0207FTE52-8R25 · Manufacturer YAGEO · `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal` · DNP
  - Resistor of the optional 3 W stern LED D17, 0.6 W: about 154 mA and 0.2 W on a full cell
  - pins: 1 → VSW; 2 → STERN_A
- **SW1** · V-154-1C25 · LCSC C5123508 · MPN V-154-1C25 · Manufacturer Omron · `RowKraft:SW_Vsize_Flat_Bottom`
  - pins: 1 A → VSW; 2 B → VBAT; 3 C → not connected
- **U1** · MCP73831T-2ACI/OT · MPN MCP73831T-2ACI/OT · Manufacturer Microchip · `Package_TO_SOT_SMD:SOT-23-5`
  - pins: 1 STAT → STAT; 2 V_{SS} → GND; 3 V_{BAT} → VBAT; 4 V_{DD} → VBUS; 5 PROG → PROG

## Nets

- **CC1** (2): J2.A5 (CC1), R5.1
- **CC1_J3** (2): J3.A5 (CC1), R7.1
- **CC2** (2): J2.B5 (CC2), R6.1
- **CC2_J3** (2): J3.B5 (CC2), R8.1
- **CHG_A** (2): D13.2 (A), R3.2
- **GND** (32): BT1.2 (-), C1.2, C2.2, D1.1 (K), D2.1 (K), D3.1 (K), D4.1 (K), D5.1 (K), D6.1 (K), D7.1 (K), D8.1 (K), D9.1 (K), D10.1 (K), D11.1 (K), D12.1 (K), D17.1 (K), J1.4 (GND), J1.5 (Shield), J2.A12 (GND), J2.B12 (GND), J2.SH (SHIELD), J3.A12 (GND), J3.B12 (GND), J3.SH (SHIELD), R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, R10.2, U1.2 (V_{SS})
- **GRN_A** (7): D1.2 (A), D2.2 (A), D3.2 (A), D4.2 (A), D5.2 (A), D6.2 (A), R1.2
- **PROG** (2): R4.1, U1.5 (PROG)
- **RED_A** (7): D7.2 (A), D8.2 (A), D9.2 (A), D10.2 (A), D11.2 (A), D12.2 (A), R2.2
- **STAT** (2): D13.1 (K), U1.1 (STAT)
- **STERN_A** (2): D17.2 (A), R11.2
- **VBAT** (4): BT1.1 (+), C2.1, SW1.2 (B), U1.3 (V_{BAT})
- **VBUS** (6): C1.1, D14.1 (K), D15.1 (K), D16.1 (K), R3.1, U1.4 (V_{DD})
- **VBUS_J1** (2): D16.2 (A), J1.1 (VBUS)
- **VBUS_J2** (4): D14.2 (A), J2.A9 (VBUS), J2.B9 (VBUS), R9.1
- **VBUS_J3** (4): D15.2 (A), J3.A9 (VBUS), J3.B9 (VBUS), R10.1
- **VSW** (4): R1.1, R2.1, R11.1, SW1.1 (A)
