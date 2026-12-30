# Connections

See if your PC is awake, wake it with one tap, and keep an eye on a Raspberry Pi.

**Adds:** 1 widget, a "Wake PC" button for Quick routines, and lines on the Status page.

## What you need

- A PC on the same home network as the tablet, connected **by cable**, with **Wake-on-LAN** switched on.
- Its IP address and its MAC address.

## Set it up

1. **Turn on Wake-on-LAN on the PC.** It is usually in two places: the BIOS/UEFI (often called "Wake on LAN" or
   "Power on by PCIe") and, on Windows, Device Manager > your network adapter > Power Management >
   "Allow this device to wake the computer".
2. **Find the addresses.** On Windows, open a terminal and run `ipconfig /all`. "IPv4 Address" is the IP,
   "Physical Address" is the MAC.
3. **Keep the IP the same.** Give the PC a fixed (reserved) address in your router, or it can change.
4. On the tablet: **Settings > Plugins > Connections**, and enter both.

## The Raspberry Pi part

Optional. It shows the Pi's temperature, memory, drives and services, and needs a small status page running on the
Pi. That page isn't published yet, so for now leave the Pi address empty. The PC part works without it.

## If the PC doesn't wake

- Many PCs can't be woken over Wi-Fi. Try a cable.
- On Windows, switch off "Fast startup" (Control Panel > Power Options).
- Check that the MAC address belongs to the cable adapter, not to Wi-Fi.

## Privacy

It only talks to the addresses you enter, inside your home network.

## What's new

### 1.0.1

- Safer handling of answers from your Pi.

### 1.0.0

- First version.
