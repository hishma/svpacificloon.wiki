The solar install: two SmartSolar 75/10 controllers and 145 W of SunPower flex panels, feeding the house bank directly. **Installed and producing** — controllers, breakers, bus bar, wiring and the 95 W bimini panel. The 50 W panel is on hand and deliberately not being mounted for now, so the boat runs on 95 W of the 145 W installed.

Part of [Charging](https://github.com/hishma/svpacificloon/wiki/Charging) — start there for the diagnosis and the wider plan.

> **Why solar matters more than its output suggests.** The MPPTs are the only charge source aboard that can terminate absorption on **tail current** — the criterion whose absence caused the bank's chronic undercharge. Set that deliberately; leaving absorption on Victron's adaptive default reproduces the same early-termination failure by another route.

## Pages

- [**Solar Shopping List**](https://github.com/hishma/svpacificloon/wiki/Solar-Shopping-List) — what is installed, what is still on hand, and the two things outstanding.
- [**Solar Controller Wiring**](https://github.com/hishma/svpacificloon/wiki/Solar-Controller-Wiring) — where the maximum power point tracking (MPPT) output lands (the house bank, never the battery switch's load side), plus fusing and placement rules.

## Outstanding

**Return the unused 285-series breakers.** That is all — the 95 W bimini panel has been working since 31 August 2026 ([DC Charging](https://github.com/hishma/svpacificloon/wiki/DC-Charging)), and the 50 W panel is deferred rather than pending.

## Manuals

In the [manuals repo](https://github.com/hishma/svpacificloon/tree/main/manuals/Charging/Solar) — blob links open a PDF in the browser.

| Component | Documents |
|---|---|
| SmartSolar MPPT controllers | [MPPT charger manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/29694-MPPT_solar_charger_manual-pdf-en.pdf) · [75/10–100/20 datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/Datasheet-SmartSolar-charge-controller-MPPT-75-10%2C-75-15%2C-100-15%2C-100-20_48V-EN.pdf) · [range overview](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/Datasheet-BlueSolar-and-SmartSolar-charge-controller-overview-EN.pdf) · [BlueSolar/SmartSolar 100/15](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/BlueSolar-%26-Smartsolar-MPPT-100-15.pdf) |
| SunPower E-Flex panels | [50 W datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/SunPower_E_Flex_50W_flexible_solar_panel_Data_sheet.pdf) · [100/110 W datasheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/SunPower_E_Flex_100W_and_110W_flexible_solar_panel_Data_sheet.pdf) · [50 W spec sheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/50w-flexible-panel-spec-sheet-0_0.pdf) |
| Victron Smart Battery Sense | [manual](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/17801-Smart_Battery_Sense_Manual-pdf-en.pdf) |
| EGIS 4703 breakers | [50–150 A surface mount](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/4703-series-surface-mount-circuit-breakers-50-150a-rev-1.1.pdf) — installed, in place of the dropped Blue Sea 285s |
| Cable glands | [DS-HD6 installation](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/DS-HD6_Installation_Instructions_-_Issue_2.pdf) · [DS-HD6-BLK drawing](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/DS-HD6-BLK_Horizontal_Double_Cable_Seal_-_Black_Technical_Drawing-Issue_4.pdf) — the 6 mm port the cable passes through |
| Fuse block / busbar | [RT-series spec sheet](https://github.com/hishma/svpacificloon/blob/main/manuals/Charging/Solar/rt-series-fuse-block-and-busbar-kits-8023-04---6100-004-specification-sheet.pdf) |
