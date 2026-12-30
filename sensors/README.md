# Sensors

Temperature, humidity and air pressure from small Wi-Fi boards you build yourself.

**Adds:** 1 widget, a Settings page with a building guide, and a line on the Status page.

## What you need

- An ESP32-C3 Super Mini board
- An AHT20 + BMP280 sensor board, 4 wires and a USB-C cable
- A 2.4 GHz Wi-Fi network, the same one the tablet is on

**The program for the board isn't published yet.** Until it is, this plugin is only useful if you already have a board
that runs it.

## Set it up

1. Add the plugin in **Settings > Plugins**, open **Sensors** and tap **How to make a sensor**. It shows the wiring.
2. Boards on your Wi-Fi appear by themselves. If one doesn't, use **Add by address**.
3. Add the Sensors widget to Home. Its gear picks which boards it shows.

## Privacy

Readings go straight from the board to the tablet, inside your home network.

## What's new

### 1.0.1

- Another device can no longer take over the place of a sensor board.

### 1.0.0

- First version.
