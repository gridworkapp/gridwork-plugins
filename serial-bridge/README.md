# Screen Control

Turns projectors and TVs on and off and picks their input, through a small ESP32 box on each screen's serial port.

**Adds:** a tab, a Home widget in 2 sizes, and the Quick routines buttons **Screens on** and **Shut down screens**.

**Needs:** one ESP32 box per screen, on the same Wi-Fi as the tablet, and a screen with a serial (RS-232) port.

**Brands:** LG, Optoma, Epson and BenQ. The commands come from the makers' manuals. They were tried with pretend screens,
not yet with real ones, so test each screen before you rely on it.

## Set it up

1. Set up the box: its page shows a **pairing code**.
2. Open **Settings > Plugins > Screen Control** and tap **Add a screen**. Tap the box in the list, or type its address.
3. Give the screen a name and a brand, then type the pairing code.
4. Tap **Test**. It only asks whether the screen is on.
5. Choose the input that **All on** picks.

## Good to know

- The software for the box can't be downloaded yet.
- Tap a screen for its inputs and to hide the picture.
- **Shut down** and **Turn off** always ask first.
- A projector needs a minute or two to warm up and to cool down. The plugin shows that, and waits.
- **Offline:** the box doesn't answer. **No answer:** the box works, but the screen is silent. Check the cable, and the
  speed under **Box and serial port**. Some TVs are always silent while they are off.
- **LG TVs** answer only to their own set number. It is 1 unless someone changed it in the TV's menu.
- Pairing codes are kept in the tablet's safe storage and are not part of its backup.
- Use it on your own Wi-Fi only. Never open a box to the internet.

## What's new

### 1.0.0
- First version: LG, Optoma, Epson and BenQ. Tried with pretend screens, not yet with real ones.
