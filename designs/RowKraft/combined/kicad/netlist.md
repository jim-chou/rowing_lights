# Netlist: RowKraft Beacon bow light - reverse engineered (rev A (c.2012 board))

Generated from `RowKraft.kicad_sch` by `common/fab/netlist_md.py`. Do not edit by hand: change the schematic, then rerun the script. `--check` fails if this file is out of date.

Net names are as KiCad gives them, without the leading `/` of local labels. A pin is written `REF.PIN` and, where the symbol names it, `REF.PIN (NAME)`. Auto-named nets (`Net-(...)`) are wired connections with no label.

23 parts, 9 nets.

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
- **D7** · Red straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D8** · Red straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D9** · Red straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D10** · Red straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D11** · Red straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D12** · Red straw-hat · `LED_THT:LED_D5.0mm_Clear`
  - pins: 1 K → GND; 2 A → RED_A
- **D13** · Yellow 5mm, charging · `LED_THT:LED_D5.0mm`
  - pins: 1 K → STAT; 2 A → CHG_A
- **J1** · USB-B · LCSC C3197714 · MPN 897-43-004-90-000000 · Manufacturer Mill-Max · `Connector_USB:USB_B_OST_USB-B1HSxx_Horizontal`
  - pins: 1 VBUS → VBUS; 2 D- → not connected; 3 D+ → not connected; 4 GND → GND; 5 Shield → GND
- **R1** · 27R · `Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal`
  - pins: 1 → VSW; 2 → GRN_A
- **R2** · 15R · `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal`
  - pins: 1 → VSW; 2 → RED_A
- **R3** · 3k3 · `Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal`
  - pins: 1 → VBUS; 2 → CHG_A
- **R4** · 2k0 · `Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal`
  - pins: 1 → PROG; 2 → GND
- **SW1** · V-154-1C25 · LCSC C5123508 · MPN V-154-1C25 · Manufacturer Omron · `RowKraft:SW_Vsize_Flat_Bottom`
  - pins: 1 A → VSW; 2 B → VBAT; 3 C → not connected
- **U1** · MCP73831T-2ACI/OT · MPN MCP73831T-2ACI/OT · Manufacturer Microchip · `Package_TO_SOT_SMD:SOT-23-5`
  - pins: 1 STAT → STAT; 2 V_{SS} → GND; 3 V_{BAT} → VBAT; 4 V_{DD} → VBUS; 5 PROG → PROG

## Nets

- **CHG_A** (2): D13.2 (A), R3.2
- **GND** (19): BT1.2 (-), C1.2, C2.2, D1.1 (K), D2.1 (K), D3.1 (K), D4.1 (K), D5.1 (K), D6.1 (K), D7.1 (K), D8.1 (K), D9.1 (K), D10.1 (K), D11.1 (K), D12.1 (K), J1.4 (GND), J1.5 (Shield), R4.2, U1.2 (V_{SS})
- **GRN_A** (7): D1.2 (A), D2.2 (A), D3.2 (A), D4.2 (A), D5.2 (A), D6.2 (A), R1.2
- **PROG** (2): R4.1, U1.5 (PROG)
- **RED_A** (7): D7.2 (A), D8.2 (A), D9.2 (A), D10.2 (A), D11.2 (A), D12.2 (A), R2.2
- **STAT** (2): D13.1 (K), U1.1 (STAT)
- **VBAT** (4): BT1.1 (+), C2.1, SW1.2 (B), U1.3 (V_{BAT})
- **VBUS** (4): C1.1, J1.1 (VBUS), R3.1, U1.4 (V_{DD})
- **VSW** (3): R1.1, R2.1, SW1.1 (A)
