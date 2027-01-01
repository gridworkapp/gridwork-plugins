# Filament

Your filament spools: what you have, where it is, and how much is left.

**Adds:** a spool library on the Printer tab.

## What you need

- The **Printer** and **Parts library** plugins. Your spools show up in the parts library too.
- Optional: a kitchen scale, to weigh a spool.

## Set it up

1. Add the plugin in **Settings > Plugins**.
2. On the Printer tab, open the filament library and add your spools. Pick the one that's on the printer.

## Good to know

- When a print ends, its grams come off the spool. A print that stopped early takes off only its share.
- If the grams of a print aren't known, it waits in a list until you fill them in.
- A spool says **Low** when 150 g or less is left. Change that amount, for all spools at once, in **Settings > Plugins > Filament**.
- The library can show one box at a time: what's in it, and which of its spools is on the printer.
- With the **Labels** plugin you can print a spool's label from the library.
- Every spool can have its own ID in plain words, like `PLA-BLACK-01`, to write on it or put on a label.
- Enter the weight of the empty spool once, and you can weigh a spool to correct what's left.

## Privacy

Everything is kept on the tablet. Deleting the plugin also deletes your spools.

## What's new

### 1.3.0

- Spools that are running low say Low, in the library and on the Printer tab. You choose from how many grams.
- See what's in each box, and move a spool to another one.
- Print a spool's label right from the library, if you have the Labels plugin.
- Fixed: the dashboard could crash when the tablet brought it back with a filament window open.
- Needs GridWork 1.5.

### 1.1.1

- Your spools are never replaced after a read error, and you're told when saving fails.

### 1.1.0

- Your spools show up in the Parts library, so that plugin is now needed.
- Every spool can have its own ID in plain words, like PLA-BLACK-01.
- Scan a label to open a spool or move it.
- Spools have a place.

### 1.0.0

- First version.
