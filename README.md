# Luminous Tide

![Luminous Tide on a 128 by 128 canvas](luminous_tide/thumbnail.png)

By [Ash Wu(hSATAC)](https://github.com/hSATAC)

An offline MicroPython and Viper plugin for a 128 × 128 Pimoroni Art Matrix running stock firmware v1.0.0. It needs no network service, SD card or firmware change.

## Install

1. Download the source for this version and extract the [luminous_tide](luminous_tide/) folder.
2. Keep the display powered and connect its programming port to your computer using a USB data cable. Connect [Thonny](https://thonny.org/) to the board's existing MicroPython interpreter.
3. Open **View → Files**. In the device pane, navigate to `/lib/plugins/`. In the computer pane, right-click **luminous_tide** and upload the whole folder. Leave the other plugins in place.
4. Check the device paths below, then press **RESET**. Open the display's usual settings page and enable **Luminous Tide**. Allow time for the current rotation to reach it.

```text
/lib/plugins/luminous_tide/
    __init__.py
    config.html
    package.json
    thumbnail.png
```

The [stock plugin loader](https://github.com/pimoroni/artmatrix/blob/main/docs/plugins.md#how-it-runs) supplies `screen` and calls `update()`. Running the file directly in Thonny bypasses that loader. If the plugin is missing, check for duplicate folder nesting and confirm the two underscores on each side of `init`.

## Try it

Every ten seconds, a fresh mix of activity draws plankton toward the adults, stirs the current and helps young jellyfish hatch. The three adults persist and up to nine young can coexist. Occasional vortices scatter sparks through the water.

For an unobstructed trial, let the scene run for a minute. Tap its name or thumbnail in the display settings to turn on **Show FPS**. After the first second the two digits at the lower left report rendered frames per second, rounded over roughly one second. The cap is 20 FPS. Watch the number during particle bursts and compare with steady swimming. The LED scan rate is separate.

Changing a setting saves the configuration and reloads the scene. Animation state stays in RAM, with no per-frame or per-batch file writes. While another plugin is showing, the simulation pauses. To stop it, toggle it off in the display settings.

## Verification

Run the tests with Python and pytest. Use a matching build of mpy-cross for the optional ARM compilation check.

The hardware trial is still pending. Host playback uses a simulated clock, so it only shows the intended cadence. The offline checks cover frame timing, screen swaps, synthetic events, bounds and the FPS option.

```sh
python -m pytest -q tests/test_luminous_tide.py
mpy-cross -march=armv7emsp -o /tmp/luminous_tide.mpy luminous_tide/__init__.py
```

Use the MicroPython revision pinned in the [firmware build script](https://github.com/pimoroni/artmatrix/blob/v1.0.0/ci/micropython.sh). The cross-compiled file is only a compilation check. Upload the four source package files listed above.

## Version history

| Version | What changed |
| --- | --- |
| [v0.1.0](https://github.com/hSATAC/artmatrix-luminous-tide/tree/v0.1.0) | Offline reef with three adult jellyfish and up to nine young |
