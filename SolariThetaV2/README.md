# SolariThetaV2 for round Amazfit watches

![Round Solari-theta with split-flap time and date](preview_360x360.png)

The round edition of [Solari-theta](../solari-theta/) adapts an airport departure board to a round display. It shows time with seconds, day and date, today's forecast high in °C, steps, heart rate and battery level.

## Models covered by the round design

| Amazfit series | Models |
| --- | --- |
| Active | Active Max |
| Balance | Balance, Balance 2, Balance 2 XT, Balance Ultra, Balance 3, Balance 3 Ti |
| Cheetah | Cheetah Pro, Cheetah Pro Kelvin Kiptum, Cheetah 2 Ultra |
| GTR | GTR 3 Pro, GTR 3 Pro Limited Edition, GTR 4 new |
| T-Rex | T-Rex 3, T-Rex 3 Pro (48mm), T-Rex Ultra 2 |

**Before downloading** · The v1.0.0 files on GitHub target only the Amazfit Balance 2. For other models, check availability in the Zepp app after approval.

## Balance 2 downloads (v1.0.0)

- [Watch face package (.zpk)](https://github.com/theo79/watchfaces/raw/refs/heads/main/SolariThetaV2/packages/SolariThetaV2-1.0.0.zpk) extracted from the original bundle
- [Original Zepp build bundle (.zab)](https://github.com/theo79/watchfaces/raw/refs/heads/main/SolariThetaV2/packages/SolariThetaV2-1.0.0.zab)

Submitted to Zepp for review as **SolariThetaV2** (app ID 1144540). For installation through the Zepp store, wait for approval. For a developer preview, follow the steps below.

## Preview on your Balance 2

Pair your Balance 2 with the Zepp app and [enable Developer Mode](https://docs.zepp.com/docs/guides/tools/zepp-app/). With Git and Node.js installed, run these commands on your computer.

```bash
git clone https://github.com/theo79/watchfaces.git
cd watchfaces/SolariThetaV2
npm install -g @zeppos/zeus-cli
zeus login
zeus preview
```

Select the Balance 2 target if prompted. In the Zepp app, open Developer Mode for your watch and use **Scan** to scan the QR code displayed in the terminal.

To build a new bundle locally, run `zeus build` in the same folder. The artwork is included. The optional asset generator uses Python, Pillow and Windows fonts.
