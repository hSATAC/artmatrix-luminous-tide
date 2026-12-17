"""Run the stock plugin without board I/O. Viper loops also work as plain Python."""

import random
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace

import pytest

PLUGIN = Path(__file__).parents[1] / "luminous_tide"
PERIOD = 1 << 30


class Surface(list):
    """Model the 32-bit stores used by the panel and catch clipped writes."""

    def __init__(self):
        super().__init__([0] * (128 * 128))

    def __setitem__(self, index, value):
        assert 0 <= index < len(self)
        super().__setitem__(index, value & 0xFFFFFFFF)


@pytest.fixture
def tide(monkeypatch):
    clock = SimpleNamespace(ms=PERIOD - 30)
    modules = {
        "time": {
            "ticks_ms": lambda: clock.ms % PERIOD,
            "ticks_diff": lambda a, b: (a - b + PERIOD // 2) % PERIOD - PERIOD // 2,
        },
        "random": {"getrandbits": random.Random(17).getrandbits},
        "micropython": {"const": int, "viper": lambda fn: fn},
        "plugin_config": {"plugin_config": lambda _, defaults: defaults},
    }
    ns = {
        "screen": Surface(),
        "memoryview": lambda surface: surface,
        "ptr32": lambda x: x,
        "ptr8": lambda x: x,
    }
    source = (PLUGIN / "__init__.py").read_text()
    with monkeypatch.context() as patch:
        for name, attrs in modules.items():
            shim = ModuleType(name)
            vars(shim).update(attrs)
            patch.setitem(sys.modules, name, shim)
        exec(compile(source, "luminous_tide", "exec"), ns)
    return ns, clock


def test_first_frame_is_opaque_with_all_three_species(tide):
    scene, _ = tide
    scene["update"]()
    pixels = scene["screen"]
    assert all(c >> 24 == 255 for c in pixels)
    rgb = [(c & 255, (c >> 8) & 255, (c >> 16) & 255) for c in pixels]
    assert any(r > 220 and 70 < g < 190 and b < 120 for r, g, b in rgb)
    assert any(r < 130 and g > 220 and b > 200 for r, g, b in rgb)
    assert any(r > 185 and g < 150 and b > 200 for r, g, b in rgb)


def test_frame_pacing_across_ticks_wrap(tide):
    scene, clock = tide
    scene["update"]()
    initial = list(scene["screen"])
    clock.ms += 32
    scene["update"]()
    assert scene["screen"] == initial
    clock.ms += 18
    scene["update"]()
    assert scene["screen"] != initial


def test_rotation_rebinds_screen_without_replaying_hidden_time(tide):
    scene, clock = tide
    scene["update"]()
    previous = scene["screen"]
    saved = list(previous)
    scene["screen"] = Surface()
    clock.ms += 300_000
    scene["update"]()
    assert previous == saved
    assert all(scene["screen"])
    assert scene["frame"] == 2


def test_completion_spawns_a_new_jelly_of_the_same_kind(tide):
    scene, _ = tide
    count = len(scene["colony"])
    scene["feed"](2, 2, 15)
    assert len(scene["colony"]) == count + 1
    assert scene["colony"][-1].kind == 2


def test_batches_renew_after_ten_seconds_of_animation(tide):
    scene, clock = tide
    scene["update"]()
    original = scene["colony"][0].target
    assert all(0 < event[0] < 200 for event in scene["events"])
    scene["frame"] = 200
    clock.ms += 50
    scene["update"]()
    assert scene["colony"][0].target != original
    assert scene["events"]
    assert all(200 < event[0] < 400 for event in scene["events"])


def test_busy_scene_stays_bounded_and_can_draw_at_the_edges(tide):
    scene, _ = tide
    for _ in range(18):
        scene["feed"](0, 2, 48)
        scene["feed"](2, 3, 6)
    assert len(scene["colony"]) == scene["MAX_JELLIES"]
    for i, animal in enumerate(scene["colony"]):
        animal.x, animal.y = (127 if i & 1 else 0), (127 if i & 2 else 0)
    scene["render"](scene["screen"])
    assert all(c >> 24 == 255 for c in scene["screen"])


def test_diagnostic_counts_rendered_frames_and_is_opt_in(tide):
    scene, clock = tide
    assert not scene["show_fps"]
    scene["show_fps"] = True
    for _ in range(11):
        scene["update"]()
        clock.ms += 100
    assert scene["fps"] == 10
    assert 0xFFFFFFFF in scene["screen"][121 * 128 : 122 * 128]


def test_new_surface_gets_a_frame_even_within_rate_limit(tide):
    scene, clock = tide
    scene["update"]()
    scene["screen"] = Surface()
    clock.ms += 10
    scene["update"]()
    assert all(scene["screen"])
