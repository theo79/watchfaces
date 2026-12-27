# Amazfit Watchfaces

A collection of free, minimalist, and functional custom watchfaces for Amazfit watches running Zepp OS.

## Supported Devices

**Round displays** · [SolariThetaV2](SolariThetaV2/) is designed for the following 16 Amazfit models.

| Amazfit series | Models |
| --- | --- |
| Active | Active Max |
| Balance | Balance, Balance 2, Balance 2 XT, Balance Ultra, Balance 3, Balance 3 Ti |
| Cheetah | Cheetah Pro, Cheetah Pro Kelvin Kiptum, Cheetah 2 Ultra |
| GTR | GTR 3 Pro, GTR 3 Pro Limited Edition, GTR 4 new |
| T-Rex | T-Rex 3, T-Rex 3 Pro (48mm), T-Rex Ultra 2 |

**Before downloading** · The v1.0.0 files on GitHub target only the Amazfit Balance 2. For other models, check availability in the Zepp app after approval.

**Square displays (390×450)** · The original designs target the Amazfit Bip 6 (Zepp OS 3.0+) and compatible square models.

- Amazfit Bip 6
- Amazfit Active
- Amazfit Active 2 (Square)
- Amazfit Active 2 NFC (Square)
- Amazfit Cheetah (Square)
- Amazfit GTS 3
- Amazfit GTS 4
- Amazfit GTS 4 mini (new)
- Rome *(Zepp OS 390×450 device)*

## Watchfaces

| Preview | Name | Description |
| :---: | :--- | :--- |
| <img src="modern-digital/assets/icon.png" width="140"> | **Modern-Digital-theta** | High-contrast digital time with live seconds, date, live weather temperature, steps arc, heart rate (BPM), battery ring, and distance (KM). |
| <img src="zepp-chrono/assets/icon.png" width="140"> | **Ivory Chrono-theta** | Warm off-white minimalist analog chronograph with charcoal subdials for live temperature, day/date, and daily steps. |
| <img src="field-pilot/assets/icon.png" width="140"> | **Field-Pilot-theta** | Full-screen matte charcoal military field-pilot dial with 24-hour track, luminous numerals, red Sunday date window, live temperature, battery, and steps. |
| <img src="aegean-theta/assets/icon.png" width="140"> | **Aegean-theta** | Swiss-inspired analog chronograph with a deep Aegean blue sunburst dial, metallic hour batons, red seconds needle, day/date window, and subdials for live weather, battery, and daily steps. |
| <img src="simple-digital-theta/assets/icon.png" width="140"> | **simple-digital-theta** | Pure-black minimalist digital watch face with oversized tall condensed time, clean top date, and three circular progress gauges for daily steps, battery level, and live weather temperature with low/high range. |
| <img src="solari-theta/assets/icon.png" alt="Solari-theta split-flap dial" width="140"> | **[Solari-theta (square)](solari-theta/)** | Inspired by airport departure boards, this split-flap display shows time with seconds, day and date, temperature, steps, heart rate, and battery level. |
| <img src="SolariThetaV2/preview_360x360.png" alt="Round Solari-theta on Balance 2" width="140"> | **[SolariThetaV2](SolariThetaV2/)** | Round edition with split-flap time and date, today's forecast high in °C, steps, heart rate and battery level. |

## Solari-theta downloads

Both the original square edition and the round edition have been submitted to Zepp for review.

**Balance 2** · [Source and preview instructions](SolariThetaV2/) · [Download v1.0.0 (.zpk)](https://github.com/theo79/watchfaces/raw/refs/heads/main/SolariThetaV2/packages/SolariThetaV2-1.0.0.zpk) · [Zepp bundle (.zab)](https://github.com/theo79/watchfaces/raw/refs/heads/main/SolariThetaV2/packages/SolariThetaV2-1.0.0.zab)

**Square watches** · Use the [original Solari-theta project](solari-theta/).

## Build & Sideload

Requires Node.js and `@zeppos/zeus-cli`:

```bash
npm install -g @zeppos/zeus-cli
cd aegean-theta # or field-pilot / modern-digital / zepp-chrono / solari-theta / SolariThetaV2
zeus login
zeus preview    # scan QR in Zepp App Developer Mode
zeus build      # outputs .zab package to dist/
```

## Support

If you like these watchfaces, consider giving this repository a ⭐ star on GitHub!

All watchfaces are 100% free and open source. If you'd like to support future designs, or request a custom watchface design, you can reach out and buy me a coffee here:

☕ **[https://ko-fi.com/theo79](https://ko-fi.com/theo79)**

projects.theo79@gmail.com

