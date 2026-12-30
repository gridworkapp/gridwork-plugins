# Labels

Prints labels with a QR code for filament rolls, parts, places and anything you type.

**Adds:** a Labels tab with your rolls, your parts and labels you type yourself, and a Settings page for the printer.

**Needs:** a label printer that understands ZPL (203 dpi), shared on your home network or connected with Bluetooth. Filament and the Parts library are optional.

## Set it up

1. Add the plugin and open **Settings > Plugins > Labels**.
2. **Network:** type the address of the computer the printer is shared from, and the printer's name there. **Bluetooth:** tap **Choose printer**.
3. Choose your label size and style, then tap **Print a test label**. **Print all 3 styles** prints one of each, to compare them.
4. Add the **Labels** tab under **Settings > Tabs** if you want to print from there.

## Good to know

- The QR code holds only the item's ID, like `PLA-BLACK-01`. No link and nothing about you.
- What you see in the preview is what is printed.
- With a shared printer that is off, the label waits and is printed later.
- Other plugins can ask Labels to print. GridWork's own may do that unless you switch it off in Settings; plugins from other makers only after you allow it.
- Bluetooth printing is new and hasn't been tested with a real printer yet. The network way has.

## What's new

### 1.0.0
- First version: labels for rolls, parts and your own text, in 3 styles.
- Bluetooth printing hasn't been tested with a real printer yet.
