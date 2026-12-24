# HackingTosh Guide with AMD Integrated Graphics

**Acer Aspire A315-23, Ryzen 5 3500U, Vega 8**

macOS Sequoia **15.8.5** with **OpenCore 1.0.8**, dual booting with Windows 11. Graphics acceleration and HDMI work.

**This is not a copy-and-paste EFI.** It is a reference from one working laptop. Back up your data before you start.

## Hardware

| Part | Model |
|---|---|
| CPU | Ryzen 5 3500U (Picasso, 4 cores) |
| GPU | Radeon Vega 8 (`1002:15D8`), 2 GB allocated |
| RAM | 20 GB |
| Storage | Kingston NV3 1 TB NVMe and Toshiba 1 TB HDD |
| Wi-Fi and Bluetooth | Intel AX210 (replaces the original Qualcomm QCA9377, which has no macOS driver) |
| BIOS | V1.21 |
| SMBIOS | MacBookPro16,3 |

## What works

| Feature | Status |
|---|---|
| Graphics acceleration | ✅ with NootedRed |
| External monitor over HDMI | ✅ only with acceleration |
| Wi-Fi | ✅ with itlwm and HeliPort |
| Bluetooth | ✅ |
| USB ports | ✅ with a custom map |
| Booting Windows from the OpenCore menu | ✅ |
| Chrome | ⚠️ restarted the whole Mac; works with hardware acceleration turned off |
| Sound, touchpad, battery and sleep | ❔ not fully tested |

## What is included

- `EFI/OC/config.example.plist`: the configuration, without serial numbers. It is a variant of the one I use. It passes `ocvalidate`, but **this exact file has not been booted**.
- `EFI/OC/ACPI`: SSDT-EC and SSDT-USBX, with their sources.
- `EFI/OC/Kexts/UTBMap.kext`: USB map for this model, made with USBToolBox.
- `tools/repair_snapshot.py`: turns off the kexts that OC Snapshot turns back on.

OpenCore, the other kexts and macOS are not included. Download them from their official sources.

## Kexts

| Kext | Version |
|---|---|
| Lilu | 1.7.2 |
| VirtualSMC and SMCBatteryManager | 1.3.8 |
| AppleALC (`alcid=69`) | 1.9.8 |
| AmdTscSync (only without ForgedInvariant) | 2.0.0 |
| NVMeFix | 1.1.3 |
| RealtekRTL8111 | 3.0.0 |
| RestrictEvents | 1.1.6 |
| ECEnabler | 1.0.6 |
| BrightnessKeys | not recorded |
| itlwm | 2.3.0 |
| IntelBluetoothFirmware and IntelBTPatcher | 2.5.0 |
| BlueToolFixup | 2.7.2 |
| VoodooPS2Controller | 2.3.7 |
| VoodooI2C | 2.9.1 |
| USBToolBox | not recorded |

AMDRyzenCPUPowerManagement and SMCAMDProcessor are listed but disabled. Delete their entries if you are not going to use them.

## Steps

1. Update the BIOS from Acer's website and turn off Secure Boot.
2. Prepare a FAT32 USB drive with OpenCore 1.0.8, the kexts above and the files in this repository. The [Dortania guide](https://dortania.github.io/OpenCore-Install-Guide/) explains each part.
3. Rename `config.example.plist` to `config.plist` and generate **your own** values for `MacBookPro16,3` with [GenSMBIOS](https://github.com/corpnewt/GenSMBIOS). Replace `MLB`, `SystemSerialNumber`, `SystemUUID` and `ROM`.
4. If your CPU does not have 4 cores, adjust the [AMD_Vanilla](https://github.com/AMD-OSX/AMD_Vanilla) patches.
5. Install macOS **without** graphics acceleration. itlwm gives no internet access in the installer unless you add your network to its `Info.plist`. Ethernet is the other option.
6. Once the system boots reliably, move on to graphics.

## Graphics acceleration

With NootedRed and AmdTscSync, the Mac restarted while loading the desktop (*TLB flush timeout*, *IPI timeout*). It became stable with all of these changes together. **I don't know which one made the difference**:

- BIOS updated from V1.08 to V1.21.
- ForgedInvariant instead of AmdTscSync. Do not use both.
- The workaround from the NootedRed documentation.
- NootedRed.

Follow the official documentation: [NootedRed](https://git.chefkiss.dev/AppleHax/NootedRed) and [chefkiss.dev](https://chefkiss.dev/applehax/nootedred/). Their kexts and config entries are left out of this repository on purpose. **Read their license**, which restricts use with AI, among other things.

## Problems I ran into

| Problem | Fix |
|---|---|
| Early hang around PCI | `npci=0x2000` in `boot-args` |
| Bluetooth turns itself off | Version 2.5.0 of the Intel kexts, `-btlfxallowanyaddr` and the two `bluetooth...` NVRAM variables |
| OpenCore boots Windows by itself | Set `Timeout` to `0` |
| Windows thinks it is running on a MacBook | `UpdateSMBIOSMode=Custom` and `CustomSMBIOSGuid=true` |
| OC Snapshot turns disabled kexts back on | `python tools/repair_snapshot.py config.plist reference_config.plist` (only acts if the snapshot added new kexts) |
| Old entries come back in the F12 menu | The BIOS recreates them if it finds their `.efi` files on the EFI partition |

Ventura and Monterey never finished booting on this laptop. I did not find the cause.

## Before you share your own EFI

Remove the serial number, MLB, UUID and ROM, and check the itlwm `Info.plist`: **it may contain your Wi-Fi password**.

## Credits

[Acidanthera](https://github.com/acidanthera), [Dortania](https://dortania.github.io), [AMD-OSX](https://github.com/AMD-OSX), [OpenIntelWireless](https://github.com/OpenIntelWireless), [USBToolBox](https://github.com/USBToolBox), [CorpNewt](https://github.com/corpnewt), VoodooI2C and ChefKiss, with special thanks to Hommage for the help with graphics.

The guide, example configuration and script were made with help from Claude (AI).

Not affiliated with Apple or Acer. Use at your own risk.
