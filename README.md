# Amazfit Bip 6 Watchfaces

A collection of free, minimalist, and functional custom watchfaces built for the **Amazfit Bip 6** (Zepp OS 3.0+, 390×450 AMOLED).

## Watchfaces

| Preview | Name | Description |
| :---: | :--- | :--- |
| <img src="modern-digital/assets/icon.png" width="140"> | **Modern Digital** | High-contrast digital time with live seconds, date, live weather temperature, steps arc, heart rate (BPM), battery ring, and distance (KM). |
| <img src="zepp-chrono/assets/icon.png" width="140"> | **Ivory Chrono-theo** | Warm off-white minimalist analog chronograph with charcoal subdials for live temperature, day/date, and daily steps. |
| <img src="field-pilot/assets/icon.png" width="140"> | **Field-Pilot-theo79** | Full-screen matte charcoal military field-pilot dial with 24-hour track, luminous numerals, red Sunday date window, live temperature, battery, and steps. |

## Build & Sideload

Requires Node.js and `@zeppos/zeus-cli`:

```bash
npm install -g @zeppos/zeus-cli
cd field-pilot # or modern-digital / zepp-chrono
zeus preview   # scan QR in Zepp App Developer Mode
zeus build     # outputs .zab package to dist/
```

## Support

If you like these watchfaces, consider giving this repository a ⭐ star on GitHub!

All watchfaces are 100% free and open source. If you'd like to support future designs, you can buy me a coffee here:

☕ **https://ko-fi.com/theo79**
