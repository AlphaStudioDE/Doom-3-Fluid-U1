# Doom 3 on a flash drive

See [portable launcher compatibility and test coverage](README.md#using-the-portable-fluid-games-launcher) before copying files. Keep all nine original pak archives in base/. Select the parent folder to use this package instead of the legacy data-only launcher.

## 1. Find the original game’s data

Open the folder that contains the **installed classic Doom 3 (2004)**. For example, a GOG installation might sit at `D:\GOG Games\DOOM 3`. In GOG Galaxy, use the game's installation-folder option. On Steam, use **Properties → Installed Files → Browse** for the classic game.

Open its **`base`** subfolder. Copy these nine files:

```text
pak000.pk4
pak001.pk4
pak002.pk4
pak003.pk4
pak004.pk4
pak005.pk4
pak006.pk4
pak007.pk4
pak008.pk4
```

These are already archives. Leave their names and extensions as they are. Copy the files themselves. The PC executable, `game00.pk4` and other `game*.pk4` files, saved games, and the `d3xp` expansion folder are unnecessary for this package. The supported data is from the original Doom 3 with the **1.3.1** update. If an older disc install is missing later archives, apply the official update first. Doom 3 BFG Edition uses different data. [dhewm3 installation and game data](https://dhewm3.org/#how-to-install)

## 2. Put the files in the right place

Extract the release ZIP, then copy its **`Doom 3`** folder to the root of the flash drive. The folder already includes the launcher and an empty `base` folder. Put the nine files **inside that `base` folder**. On a Windows drive named `E:`, the first file would be `E:\Doom 3\base\pak000.pk4`.

```text
USB drive/
└── Doom 3/
    ├── fluid-game.json
    ├── bin/
    ├── lib/
    ├── alsoft.conf
    └── base/
        ├── pak000.pk4
        ├── pak001.pk4
        ├── pak002.pk4
        ├── pak003.pk4
        ├── pak004.pk4
        ├── pak005.pk4
        ├── pak006.pk4
        ├── pak007.pk4
        └── pak008.pk4
```

## 3. Launch on the printer

1. Use a Fluid build with the **portable USB Games** platform and its Mali runtime. Attach the flash drive and a USB controller. Keep the printer idle and enable **Root Access** in U1 settings.
2. Open **Fluid Labs → Games → Add game**, enter the **Doom 3** folder, select **Use this folder**, then choose **Play from USB**.
3. Select **Doom 3** in the Games list. An attached USB Audio Class speaker can be used if USB audio is enabled in Games settings.
4. To exit, press **Start** to open the pause menu and hold both shoulder buttons **L1 + R1** for around two seconds. Leave the flash drive connected until Fluid is back. Saves go to printer storage.

If the picker does not recognise the folder, check that `fluid-game.json` is next to `bin`, `lib` and `base`. A launch that stops before the title screen can be caused by a missing or misnamed `.pk4`, a Fluid build without portable Games support, or the printer being busy.
