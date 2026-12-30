# Doom 3 for FluidU1

> **FluidU1 1.3.8 · Compatibility check**  
> The v0.1.0-lab ZIP matches the 1.3.8 Games profile. We compared the manifest and every file listed in the firmware’s checksum table. Keep the original base folder alongside the launcher and check that all nine numbered PK4 files are present. Earlier gameplay results were measured on previous builds. We have not run this package on a printer with 1.3.8 yet.

I wanted to see if the Snapmaker U1 could run the classic Doom 3 on its own little screen. After testing the engine, USB controller and several display paths on the printer, I put together a USB package you can add to FluidU1 Games just like any other portable game.

The download contains the ARM64 engine and the libraries it needs for this port. **You supply the nine data files from your own copy of the original Doom 3.** I used the classic GOG installation to verify the layout.

[Download Doom 3 for FluidU1](https://github.com/AlphaStudioDE/Doom-3-Fluid-U1/releases/tag/v0.1.0-lab)

**[USB package · v0.1.0-lab](https://github.com/AlphaStudioDE/Doom-3-Fluid-U1/releases/download/v0.1.0-lab/Doom-3-Fluid-U1-v0.1.0-lab.zip)** · [Verify the download and check compatibility](LAUNCH-CHECK.md)

## Using the portable FluidU1 Games launcher

On a build with the Games adapter, open **FluidU1 Labs → Games → Add game**, select **Doom 3**, then choose **Use this folder**. Play from USB with the drive connected or choose **Copy to printer** with at least 1 GiB free beyond the package size. Copying will stop if a local installation already exists.

Keep all nine original pak archives in base/. Select the parent folder to use this package instead of the legacy data-only launcher. Keep the original `fluid-game.json` and runtime files together. If the folder is missing from Games, check that your FluidU1 build includes the matching **v0.1.0-lab** profile. Editing the manifest or mixing files from different releases can prevent launch.

**Tested on a Snapmaker U1** — The classic GOG data reached the LCD. Startup showed a long frame gap and a warning about non-ASCII input. We launched the adapter directly from internal test storage with sound muted and verified FluidU1 returned after a timed stop. USB selection from the touchscreen and normal controller exit remain to be checked on the integrated build.

## What goes on the flash drive

1. Extract `Doom-3-Fluid-U1-v0.1.0-lab.zip` and copy the resulting **`Doom 3`** folder to the flash drive.
2. On your computer, open the **`base`** folder inside the installed **classic Doom 3 (2004)**. Copy **`pak000.pk4` through `pak008.pk4`** into **`Doom 3/base/` on the flash drive**. Keep the nine archives intact.
3. Eject the drive, connect it and a USB controller to the U1, and open **FluidU1 Labs → Games → Add game → Doom 3 → Use this folder → Play from USB**.
4. Open **Doom 3** from Games. To return to FluidU1 with the controller, open the pause menu with **Start** and hold **L1 + R1** together for about two seconds.

**Requires a FluidU1 build with portable USB game support and its Mali runtime.** Launch while the U1 is idle with **Root Access** enabled. This is a LAB preview.

The [USB setup guide](USB-SETUP.md) shows the exact folder tree, how to find the files in GOG or Steam, and how to check for missing files.

## On the U1

<img src="screenshots/doom3-u1.png" width="480" height="320" alt="Doom 3 gameplay captured on the Snapmaker U1 display">

The screenshot is from a hardware test using the original game data. If you try the port, I’d like to hear what controller you used and how it ran on your U1.

— Damian Borkowski

Thanks to Paweł Jarczak and the FluidU1 project, and to the authors of [d3es-multithread](https://github.com/emileb/d3es-multithread), [dhewm3](https://dhewm3.org/) and the original Doom 3 engine. The release includes the relevant notices and a separate corresponding-source archive. Game data comes from your installation.
