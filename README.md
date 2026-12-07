# NetScanNotebook: Local Subnet Scanner with Persistent Host Notes

[![Download Latest Release](https://img.shields.io/github/v/release/SOSTRAX/NetScanNotebook?style=for-the-badge&logo=github&color=2ea44f&label=Download%20.exe)](https://github.com/SOSTRAX/NetScanNotebook/releases/latest)

![NetScanNotebook](Screenshot-v1.0.0.png)


## 🚀 Quick Download

| Platform | File | Link |
| :--- | :--- | :--- |
| **Windows** | Portable Executable (`.exe`) | [📥 Download Latest Version](https://github.com/SOSTRAX/NetScanNotebook/releases/latest) |

> 💡 **Tip:** Check out all releases and source assets on the [Releases Page](https://github.com/SOSTRAX/NetScanNotebook/releases).


Originally released as mDNS Network Scanner. Rebranded to NetScanNotebook to better reflect its focus on local discovery, device inventory, and persistent notes.

Fast, Windows-native network discovery for people who want a clean view of what is actually on their local network.

NetScanNotebook identifies active devices, resolves host metadata, audits common ports, and keeps per-device notes tied to the real MAC address so they remain useful across IP changes. It is built for subnet scans, custom ranges, and fast rescan workflows.

This is the part that sets it apart: unlike many network scanners that only list devices, NetScanNotebook lets you attach notes to each device and keep that context even as IP addresses change.

## Features

- Active interface and subnet discovery
- Custom IP / range / CIDR scanning
- ICMP ping sweeps and Windows ARP probing
- Hostname and NetBIOS resolution
- MAC-based vendor lookup
- Common port auditing
- Open a device's HTTP page from the right-click menu when port 80 is open
- Green-highlighted new discoveries on rescan
- Persistent per-device notes keyed by MAC address
- Automatically select the detected interface/subnet when only one is available
- Start Scan clears previous results; Rescan retains them for comparison
- Sortable, filterable results grid
- Excel / CSV export

## Supported targets

```text
192.168.1.0/24
10.40.61.38-67
10.40.61.38-10.40.61.67
10.40.61.66
```

## Why it exists

This tool is designed for quick local network visibility and organized device tracking across repeated scans. Whether you are validating a subnet, auditing a lab environment, or documenting devices across a changing IP layout, the scanner keeps the results readable and actionable.

## Notes

- Built for Windows environments
- Device notes are saved locally and associated only by normalized MAC address, not IP, which helps preserve context as addresses change
- Notes cannot be persisted until a device's MAC address has been resolved
- The Clear action resets the active query and sort state
- Newly discovered devices are highlighted in green during rescans

## Requirements

- Python 3.10+
- Windows

The app will automatically install missing required Python packages the first time it starts if they are not already available. Manual installation is optional but can be useful for a standard local setup.

```powershell
pip install -r requirements.txt
```

## Run it

```powershell
python .\NetScanNotebook.py
```

## Version

Current version: 1.0.10

## License

This project is distributed under a custom SOSTRAX Shared Source License. Commercial use requires a separate written license agreement.

## Attribution

Designed by Michael Dietz  
SOSTRAX  
mike@sostrax.com

