# Filament humidity

Shows how dry your filament box is, and warns you when it gets damp.

**Adds:** 1 widget, the humidity next to your filament, a warning, a Settings page and a line on the Status page.

**Needs:** the [Sensors](../sensors/README.md) and [Filament](../filament/README.md) plugins, which are added with it, and
a sensor board in your filament box.

## Set it up

1. Set up the board in **Settings > Plugins > Sensors**.
2. In **Settings > Plugins > Filament humidity**, pick the board that is in your filament box.
3. Choose the humidity it should warn above.
4. Add the **Filament box** widget to Home if you like. Small, it shows the number. Bigger, it adds the last day as a
   chart. Tap it for the last day or week.

The history comes from the Sensors plugin and goes back 7 days. It fills up while the sensor is being read.

## What's new

### 1.1.0

- See the humidity of the last day or week as a chart, on the plugin's Settings page.
- New Home widget, "Filament box": how dry your box is now, with the last day as a chart on the bigger sizes.
- New button for Quick routines, "Open filament humidity": the number and the chart over any tab, also without the widget.
- Needs GridWork 1.5.

### 1.0.0

- First version.
