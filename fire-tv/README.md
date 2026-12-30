# Fire TV

Open TV apps, use a remote, and turn the TV on or off from the tablet.

**Adds:** 1 widget with your app shortcuts, a remote, and "TV on", "TV off" and "TV home" buttons for Quick routines.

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

## Privacy

It only talks to the address you enter, inside your home network.

## What's new

### 1.1.0

- Plugins you allow can control your TV. Each one has its own switch, off at first.

### 1.0.0

- First version.
