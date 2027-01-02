# Printer

Your Bambu Lab printer on the wall: how far the print is, a live picture and the controls you need most.

**Adds:** a widget, its own tab, and a note when a print ends or something needs you.

## What you need

- A Bambu Lab printer on the same network as the tablet. It's made and tested with an **A1 mini**; others may work.
- For the controls: **LAN-only mode** and **Developer Mode** switched on, on the printer's own screen.
  LAN-only mode takes the printer off Bambu's cloud, so the Bambu Handy app no longer reaches it.

## Set it up

1. On the printer's screen, look up its **IP address**, **access code** and **serial number**.
2. Add the plugin in **Settings > Plugins**, open **Printer** and fill in those three.
3. The Printer tab shows the printer within a few seconds.

Tip: give the printer a fixed address in your router, so it doesn't change.

## What it can do

- Pause, resume and stop a print, change the speed, switch the light, home and move the head, load and unload filament.
- Two **Quick routines** buttons: "Printer light on" and "Printer light off". They only count as done when the printer says so.
- **Print a file** that is already on the printer, from the ⋯ on its tab. Off until you switch it on in Settings. Every
  print needs a hold and your fingerprint; no AI, other plugin, phone or routine can start one.
- **Hotends:** keep a list of yours with size and steel, and tap the one that is on. "Print a file" then warns you when a
  file is made for another size, or when the filament needs hardened steel. It also keeps an estimate of the hours each one
  has printed: only printing that GridWork sees counts, and you can correct the number.
- The **Filament** plugin adds a spool library to its tab.

## Privacy

The tablet talks straight to the printer on your own network. The access code stays on the tablet. Pictures you save go
to the tablet's own photos. Deleting the plugin deletes the address, access code, serial number and your hotend list.
The Kiln button opens the website kiln3d.com.

## What's new

### 1.4.0

- New Hotends button on the Printer tab: your own list, which one is on, and about how many hours each has printed.
- Print a file warns you when a file is for another hotend size, or when the filament needs hardened steel.

### 1.3.1

- Print a file now opens files made by Bambu Studio. Before, it said "This file isn't sliced".

### 1.3.0

- Two new Quick routines buttons: Printer light on and Printer light off.
- Print a file that is already on the printer, from the ⋯ on its tab. Off until you switch it on, and every print needs your fingerprint.
- Needs GridWork 1.5.

### 1.2.1

- Your access code now only goes to your own printer. If its identity changes, you can trust it again in Settings.
- Odd camera pictures and messages are ignored.

### 1.2.0

- Plugins you allow can see and pause a print. Each one has its own switch, off at first. None can start one.

### 1.1.0

- Works with the Remote Access plugin.

### 1.0.0

- First version.
