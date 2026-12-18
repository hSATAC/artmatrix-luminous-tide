# Luminous Tide

![Luminous Tide on a 128 by 128 canvas](luminous_tide/thumbnail.png)

By [Ash Wu(hSATAC)](https://github.com/hSATAC)

Three luminous jellyfish drift through a living reef. This MicroPython and Viper plugin runs locally on a 128 × 128 Pimoroni Art Matrix with stock firmware v1.0.0. It works offline by default. An optional JSON feed lets you shape the scene with your own data.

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

Leave **JSON URL** blank to start with a random reef. Every ten seconds of animation the colony gets a fresh mix of activity. Three adults persist and up to nine young can coexist.

Watch for an adult gathering light for 14 frames (0.7 seconds at 20 FPS). It releases a wave in its own colour. Nearby jellyfish flash and recoil first, followed by more distant ones. The moving water sways tentacles and sea grass, scatters fish and lights up plankton.

For an unobstructed trial, let the scene run for a minute. Tap its name or thumbnail in the display settings to turn on **Show FPS**. After the first second the two digits at the lower left report rendered frames per second, rounded over roughly one second. The cap is 20 FPS. Watch the number during particle bursts and compare with steady swimming. The LED scan rate is separate.

Changing a setting saves the configuration and reloads the scene. Animation state and JSON responses stay in RAM. The [stock fetcher](https://github.com/pimoroni/artmatrix/blob/v1.0.0/modules/python/fetch.py) can save a new or changed DNS address to flash. A DNS lookup can briefly stall playback. Polling and animation pause while another plugin is showing.

## Optional JSON feed

Open **Luminous Tide** in the display settings. Enter an HTTP or HTTPS URL that the board can reach and set **Poll interval (seconds)** to a whole number from 1 to 3600. The default is 10. You can use a hostname or IPv4 address, an optional port, a path and a query string. Use a trusted endpoint with no secrets. The display stores the URL in its settings and the [stock TLS client](https://github.com/pimoroni/artmatrix/blob/v1.0.0/modules/python/fetch.py#L282-L288) skips certificate verification.

Respond to a GET request with HTTP 200 and up to 4 KiB of JSON. For example, this sample draws plankton toward the cyan jellyfish, stirs the water, gives the orange jellyfish a chance to spawn and sends a violet wave across the reef.

```json
{
  "cyan": {"gather": 70, "current": 30},
  "orange": {"bloom": 50},
  "violet": {"wave": 80}
}
```

Each colour accepts any combination of the four effects. Include at least one recognised effect. Use whole numbers from 0 to 100, with higher numbers giving stronger effects. Missing effects count as zero.

| Effect | What changes |
| --- | --- |
| `gather` | Draws more glowing plankton toward the adult and increases its size. |
| `current` | Stirs a stronger current, makes the adult pulse and increases its size. |
| `bloom` | Releases sparks and adds energy toward hatching a baby of the same colour. |
| `wave` | Sends a wave through the colony. Only the strongest colour launches a wave per response. |

Each valid response replaces pending effects. A wave already in motion finishes first. A constant value triggers the effect again on every poll. For a single pulse, return a positive value once, then return zero. For example, `{"cyan":{"wave":0}}` keeps the reef swimming quietly. A timeout, a failed request, an oversized body or invalid data switches the colony to random activity until the next valid response. Clear the URL to stop polling.

## Verification

Run the tests with Python and pytest. Use a matching build of mpy-cross for the optional ARM compilation check.

Version 0.1.0 ran on an Art Matrix. The revised wave and optional feed in 0.2.0 have been exercised with the Unix port of MicroPython, including local HTTP and HTTPS servers. The frame rate of this revision on hardware is still unmeasured.

```sh
python -m pytest -q tests/test_luminous_tide.py
mpy-cross -march=armv7emsp -o /tmp/luminous_tide.mpy luminous_tide/__init__.py
```

Use the MicroPython revision pinned in the [firmware build script](https://github.com/pimoroni/artmatrix/blob/v1.0.0/ci/micropython.sh). The cross-compiled file is only a compilation check. Upload the four source package files listed above.

## Version history

| Version | What changed |
| --- | --- |
| [v0.2.0](https://github.com/hSATAC/artmatrix-luminous-tide/tree/v0.2.0) | Optional JSON feed with direct controls and offline fallback |
| [v0.1.1](https://github.com/hSATAC/artmatrix-luminous-tide/tree/v0.1.1) | Waves that travel through the jellyfish, fish and sea grass |
| [v0.1.0](https://github.com/hSATAC/artmatrix-luminous-tide/tree/v0.1.0) | Offline reef with three adult jellyfish and up to nine young |
