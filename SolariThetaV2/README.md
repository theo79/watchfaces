# SolariThetaV2 for round Amazfit watches

![Round Solari-theta with split-flap time and date](preview_360x360.png)

The round edition of [Solari-theta](../solari-theta/) adapts an airport departure board to a round display. It shows time with seconds, day and date, today's forecast high in °C, steps, heart rate and battery level.

## Supported watches (480×480)

Zepp detects 11 device IDs across four Amazfit models. Choose the package for your watch.

| Amazfit model | Zepp device IDs | Download v1.0.0 |
| --- | --- | --- |
| Balance | 8519937, 8519939 | [Balance (.zpk)](https://github.com/theo79/watchfaces/raw/refs/heads/main/SolariThetaV2/packages/SolariThetaV2-Balance-1.0.0.zpk) |
| Balance 2 | 9568512, 9568513, 9568515 | [Shared .zpk](https://github.com/theo79/watchfaces/raw/refs/heads/main/SolariThetaV2/packages/SolariThetaV2-1.0.0.zpk) |
| T-Rex 3 | 8716544, 8716545, 8716547 | [Shared .zpk](https://github.com/theo79/watchfaces/raw/refs/heads/main/SolariThetaV2/packages/SolariThetaV2-1.0.0.zpk) |
| T-Rex 3 Pro (48mm) | 10551552, 10551553, 10551555 | [Shared .zpk](https://github.com/theo79/watchfaces/raw/refs/heads/main/SolariThetaV2/packages/SolariThetaV2-1.0.0.zpk) |

The [full Zepp bundle (.zab)](https://github.com/theo79/watchfaces/raw/refs/heads/main/SolariThetaV2/packages/SolariThetaV2-1.0.0.zab) contains both packages. If you downloaded the earlier Balance 2 build, download the updated package above. Both builds carry version 1.0.0.

Submitted to Zepp for review as **SolariThetaV2** (app ID 1144540). For installation through the Zepp store, wait for approval. For a developer preview, follow the steps below.

## Preview on your watch

Pair your watch with the Zepp app and [enable Developer Mode](https://docs.zepp.com/docs/guides/tools/zepp-app/). With Git and Node.js installed, run these commands on your computer.

```bash
git clone https://github.com/theo79/watchfaces.git
cd watchfaces/SolariThetaV2
npm install -g @zeppos/zeus-cli
zeus login
zeus preview
```

All four models share the `balance2` project target. Choose your paired watch if prompted. In the Zepp app, open Developer Mode for your watch and use **Scan** to scan the QR code displayed in the terminal.

To build a new bundle locally, run `zeus build` in the same folder. The artwork is included. The optional asset generator uses Python, Pillow and Windows fonts.
