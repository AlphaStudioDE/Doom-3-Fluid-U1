# Doom 3 on Fluid U1

Use the original 2004 PC edition. Put all nine pak archives in Doom 3/base and select Doom 3 in Games.

## Verify the download

Download [Doom-3-Fluid-U1-v0.1.0-lab.zip](https://github.com/AlphaStudioDE/Doom-3-Fluid-U1/releases/download/v0.1.0-lab/Doom-3-Fluid-U1-v0.1.0-lab.zip) from the [release page](https://github.com/AlphaStudioDE/Doom-3-Fluid-U1/releases/tag/v0.1.0-lab). Run one of these commands from the download directory and compare the result with the SHA-256 below.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\Doom-3-Fluid-U1-v0.1.0-lab.zip'
```

```sh
sha256sum 'Doom-3-Fluid-U1-v0.1.0-lab.zip'
```

```text
e113190dbca217480c0dc3c8481d5e2f53971a09646074634d21fded383bc776
```

## Before starting

Use a Fluid build with the matching Games adapter. The presence of the Games menu alone does not confirm compatibility. If the launcher does not recognize the folder, check the folder layout in the [setup guide](README.md) and confirm adapter support with the firmware maintainer. Keep the printer idle and leave the drive connected until Fluid returns.

The U1 integration tests used internal storage. Touchscreen registration from removable media, normal controller exit and save recovery still need a full test on the integrated firmware.
