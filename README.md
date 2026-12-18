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

Every ten seconds, a fresh mix of activity draws plankton toward the adults, stirs the current and helps young jellyfish hatch. The three adults persist and up to nine young can coexist.

Before a wave, one adult contracts and gathers light for 14 frames (0.7 seconds at 20 FPS). It releases a wave in its own color. Nearby jellyfish flash and recoil first, followed by more distant ones. The moving water sways tentacles and sea grass, scatters fish and lights up plankton. Pulses during the same wave add to its strength up to a limit.

For an unobstructed trial, let the scene run for a minute. Tap its name or thumbnail in the display settings to turn on **Show FPS**. After the first second the two digits at the lower left report rendered frames per second, rounded over roughly one second. The cap is 20 FPS. Watch the number during particle bursts and compare with steady swimming. The LED scan rate is separate.

Changing a setting saves the configuration and reloads the scene. Animation state stays in RAM, with no per-frame or per-batch file writes. While another plugin is showing, the simulation pauses. To stop it, toggle it off in the display settings.

## Verification

Run the tests with Python and pytest. Use a matching build of mpy-cross for the optional ARM compilation check.

Version 0.1.0 ran on an Art Matrix. The wave in 0.1.1 has been tested on the Unix port of MicroPython with a simulated clock. Its frame rate on hardware is still unmeasured. Offline checks cover frame timing, screen swaps, synthetic events, wave propagation and recovery, bounds and the FPS option.

```sh
python -m pytest -q tests/test_luminous_tide.py
mpy-cross -march=armv7emsp -o /tmp/luminous_tide.mpy luminous_tide/__init__.py
```

Use the MicroPython revision pinned in the [firmware build script](https://github.com/pimoroni/artmatrix/blob/v1.0.0/ci/micropython.sh). The cross-compiled file is only a compilation check. Upload the four source package files listed above.

## Version history

| Version | What changed |
| --- | --- |
| [v0.1.1](https://github.com/hSATAC/artmatrix-luminous-tide/tree/v0.1.1) | Waves that travel through the jellyfish, fish and sea grass |
| [v0.1.0](https://github.com/hSATAC/artmatrix-luminous-tide/tree/v0.1.0) | Offline reef with three adult jellyfish and up to nine young |
