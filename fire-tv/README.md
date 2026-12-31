# Fire TV

Open TV apps, use a remote, turn the TV on or off, and set a sleep timer from the tablet.

**Adds:** 1 widget with your app shortcuts, a remote with a sleep timer, and "TV on", "TV off", "TV home" and
"TV off in 30 / 60 / 90 min" and "Stop the TV timer" buttons for Quick routines.

## What you need

- A Fire TV stick, cube or TV on the same home network as the tablet.
- **ADB debugging** switched on, on the Fire TV.

## Set it up

1. On the Fire TV: **Settings > My Fire TV > About**, and press the select button on the device name 7 times. That
   shows the developer options.
2. **Settings > My Fire TV > Developer options > ADB debugging: On.**
3. **Settings > My Fire TV > About > Network** shows the IP address. Give the Fire TV a fixed (reserved) address in your
   router, or it can change.
4. On the tablet: **Settings > Plugins > Fire TV**, and enter the address.
5. Press any button on the tablet's remote. The TV asks **Allow USB debugging?** Tick "Always allow from this
   computer" and choose OK.

Menu names differ a little between Fire TV models.

## Good to know

- With ADB debugging on, other devices in your home network can ask to connect too. Only allow the ones you know.
- The tablet connects only when you press something and lets go again right after, so other apps can use the TV as well.
- "TV on" and "TV off" put the Fire TV to sleep or wake it. Whether the screen follows depends on the HDMI-CEC setting of
  your TV.
- The sleep timer runs on the tablet, so the tablet has to stay on. If the TV doesn't answer when the time is up, the
  tablet keeps trying for 10 minutes.

## Privacy

It only talks to the address you enter, inside your home network.

## What's new

### 1.2.0

- Sleep timer: tap the moon on the remote and the TV turns off after 30, 60 or 90 minutes. You can stop it any time.
- New buttons for Quick routines: "TV off in 30 min", "TV off in 60 min", "TV off in 90 min" and "Stop the TV timer".
- A "TV off in .. min" button counts down while its timer runs. Tap it for one more minute or to stop.
- The Quick routines buttons now say so when the TV didn't do what you asked, for example when it is still on after
  "TV off".
- "TV off" now also works while the screensaver is on.
- "TV off" pressed twice quickly can't turn the TV back on anymore.
- Needs GridWork 1.5.

### 1.1.0

- Plugins you allow can control your TV. Each one has its own switch, off at first.

### 1.0.0

- First version.
