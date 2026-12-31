# Lights

Switch, dim and color your lights from the tablet, one by one or a whole room.

**Adds:** widgets for lights and rooms, and buttons for Quick routines.

## What you need

- **Tuya or Smart Life** lights that use protocol version **3.3**, on the same home network as the tablet. Other versions
  don't work yet.
- For each light: its **IP address**, its **device ID** and its **local key**. The ID and key come from the
  [Tuya developer site](https://developer.tuya.com), with a free developer account linked to your Smart Life app.

## Set it up

1. In your router, give each light a fixed (reserved) address, or it can change.
2. On the tablet: **Settings > Plugins > Lights > Add light**. Enter the name, address, device ID and local key, then
   **Save & restart**. The dashboard restarts in about 2 seconds.
3. Put a **Lights** widget on Home.

Adding a light to Smart Life again gives it a new local key. Enter the new one on the tablet if a light stops answering.

## Privacy

- The tablet talks straight to your lights, inside your home network. Nothing goes to the Tuya cloud.
- The local keys are saved on the tablet. A saved key is never shown again.
- Deleting the plugin also deletes your lights, their keys, names and rooms.

## What's new

### 1.2.0

- New **Quick routines** buttons for each room, like "Office on" and "Office off".
- A light button only counts as done when the light really switched, so a routine can tell you what failed.
- Needs GridWork 1.5.

### 1.1.1

- One bad saved key no longer stops all the lights.
- If only some lights changed, you're told.

### 1.1.0

- Works with the Remote Access plugin.

### 1.0.0

- First version.
