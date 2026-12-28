# AirPlay-Windows

Free (GPLv3) AirPlay mirror + audio receiver for Windows — turn a Windows PC into an AirPlay receiver so an iPhone/iPad/Mac can mirror its screen or stream audio to it.

![Build](https://github.com/Thomas-lab17/AirPlay-Windows/actions/workflows/build-airplay-windows.yml/badge.svg)

**Français** : guide d'utilisation complet — [Lire en français](README.fr.md)

## Installation

Download the latest release from the [Releases page](https://github.com/Thomas-lab17/AirPlay-Windows/releases/latest). Pick the **x64** MSI or portable ZIP for virtually all PCs; choose **arm64** only on Windows-on-ARM devices.

After installing, control AirPlay-Windows from its tray icon! Right-click it to start or stop AirPlay. \
You can also set it to run automatically when your PC starts (tick **Open AirPlay-Windows at login** in the app window).

> [!IMPORTANT]
> *Why is Windows Defender / SmartScreen complaining during installation?*
>
> ![alt text](stuff/defender.png "defender")
>
> Just click on `More info` and it will let you install. It complains because the executable is not signed. If you don't trust this software you can always build it yourself! See [Building from source](#building-from-source) below.
>
> If prompted by Windows Firewall, please **allow** AirPlay-Windows to ensure it functions properly.

## First run

On first launch, AirPlay-Windows checks whether Apple's **Bonjour Service** (mDNS) is installed on your PC:

- If it is not present, you are asked whether to install it now. Installing is recommended for reliable AirPlay device discovery. Follow any UAC prompt; once the installation completes, the app restarts.
- You can decline and run without it. The server can still run, but the following conditions must then be met:
  1. Both devices must be connected to the same local network.
  2. Bluetooth must be enabled on both devices.
  3. Bluetooth Discovery must remain enabled in AirPlay-Windows.

  Without Bonjour, your devices may still be unable to find each other.

## Configuration

UxPlay arguments are read from `arguments.txt`.

Configuration precedence:

1. `%ProgramData%\AirPlay-Windows\arguments.txt`
2. `%APPDATA%\Thomas-lab17\AirPlay-Windows\arguments.txt`
3. built-in default: `-n AirPlay-Windows -nh`

The machine-wide file takes precedence when it exists, allowing administrators
to enforce a shared configuration. When it is absent, each user can maintain
their own configuration under `%APPDATA%`.

Environment variables are expanded when the app starts. For example:

```text
-n %COMPUTERNAME% -nh
```

After editing `arguments.txt`, restart the app to apply the new arguments.

By default (`-scrsv 1`), AirPlay-Windows keeps the display and PC awake during
screen mirroring and audio playback, including Audio Only mode. Normal idle
timeouts resume when playback ends. Use `-scrsv 0` to leave power management to
Windows or `-scrsv 2` to keep both awake even while waiting for a connection.

### Alternative discovery: Bluetooth LE beacon

AirPlay-Windows ships with a Bluetooth LE beacon as an alternative discovery
path when regular mDNS (Bonjour) discovery does not find your PC. Tick
**Enable Bluetooth Discovery** in the app window (it is enabled by default) and
the server advertises itself over Bluetooth LE, so your iPhone/iPad/Mac can
still discover it.

## Known issues

- Sometimes, just after connecting the iPhone to AirPlay-Windows, the stream appears but is frozen. Reconnecting a second time fixes this. Probably an upstream issue, possibly already fixed in a newer UxPlay version.
- There is a risk of lag after iOS updates; if you experience it, check for a newer release.

## Building from source

Please see [BUILDING.md](./docs/BUILDING.md).

For local development (x64 and ARM64): after installing MSYS2, the complete local build is one PowerShell command:

```powershell
.\build.ps1 package -Architecture x64
.\build.ps1 package -Architecture arm64
```

Each command produces a verified portable ZIP and MSI under the corresponding
`out\<architecture>\artifacts` directory. See the [developer
guide](./docs/DEVELOPERS-GUIDE.md) for prerequisites and additional commands.

## Reporting Issues

Please report issues related to the build system created with GitHub Actions in this repository. For issues related to other parts of this software, report them in their respective repositories (see [Credits](#credits)).

## Credits

AirPlay-Windows is a fork of [leapbtw/uxplay-windows](https://github.com/leapbtw/uxplay-windows). The AirPlay engine is [UxPlay](https://github.com/FDH2/UxPlay) (GPLv3).

AirPlay-Windows is not affiliated with or endorsed by Apple Inc. AirPlay is a trademark of Apple Inc.

## License

Please take a look at the [LICENSE](./docs/LICENSE.rtf) (GPLv3).
