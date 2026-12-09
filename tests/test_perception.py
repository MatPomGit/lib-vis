import sys
import os
import json
import re
import tomllib
from dataclasses import asdict
from importlib.metadata import metadata, version
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
INSTALLED = os.environ.get("LIB_VIS_INSTALLED_TEST") == "1"
if not INSTALLED:
    sys.path.insert(0, str(ROOT / "src"))
import lib_vis
from lib_vis import Frame, measure_quality, pair_frames

def depth(t=0, clock="sim", values=(1.0, 0.0, float("nan"), 3.0), sensor="d"):
    return Frame(sensor, clock, t, "depth", 2, 2, "m", values)

class PerceptionTests(unittest.TestCase):
    def test_quality(self):
        q = measure_quality(depth())
        self.assertEqual((q.valid_fraction, q.minimum, q.maximum, q.mean), (0.5, 1, 3, 2))
    def test_empty_valid(self):
        self.assertIsNone(measure_quality(depth(values=(0, -1, float("nan"), float("inf")))).mean)
    def test_shape_and_units(self):
        with self.assertRaises(ValueError):
            Frame("x", "sim", 0, "rgb", 1, 1, "uint8", (1, 2))
        with self.assertRaises(ValueError):
            Frame("x", "sim", 0, "depth", 1, 1, "mm", (1,))
        with self.assertRaises(ValueError):
            Frame("x", "sim", True, "rgb", 1, 1, "uint8", (1, 2, 3))
    def test_one_to_one_and_tolerance(self):
        a, b = [depth(10), depth(11)], [depth(10, sensor="r")]
        self.assertEqual(pair_frames(a, b, 5), [(a[0], b[0])])
        self.assertEqual(pair_frames([depth(100)], b, 5), [])
    def test_cross_clock_rejected(self):
        with self.assertRaises(ValueError):
            pair_frames([depth()], [depth(clock="other")], 1)
    def test_rgb_and_lwir(self):
        self.assertEqual(measure_quality(Frame("rgb","sim",0,"rgb",1,1,"uint8",(0,128,255))).valid_fraction,1)
        self.assertEqual(measure_quality(Frame("thermal","sim",0,"lwir",2,1,"K",(0,300))).mean,300)

class CameraTests(unittest.TestCase):
    def test_round_trip(self):
        from lib_vis import CameraIntrinsics
        camera = CameraIntrinsics(400, 500, 320, 240)
        point = camera.deproject(420, 290, 2)
        self.assertEqual(point, (0.5, 0.2, 2))
        self.assertEqual(camera.project(*point), (420, 290))
    def test_invalid_depth_and_intrinsics(self):
        from lib_vis import CameraIntrinsics
        with self.assertRaises(ValueError):
            CameraIntrinsics(0, 400, 0, 0)
        camera = CameraIntrinsics(400, 400, 0, 0)
        for z in (0, -1, float("nan")):
            with self.assertRaises(ValueError):
                camera.deproject(1, 2, z)

class PublicContractTests(unittest.TestCase):
    def test_declared_exports(self):
        contract = json.loads((ROOT / "contracts/api.json").read_text())
        self.assertEqual(set(lib_vis.__all__), set(contract["public_entrypoints"]))
        for name in contract["public_entrypoints"]:
            self.assertTrue(hasattr(lib_vis, name), name)
        if INSTALLED:
            self.assertFalse(Path(lib_vis.__file__).resolve().is_relative_to(ROOT))
            self.assertEqual(version("lib-vis"), contract["api_version"])
            self.assertEqual(metadata("lib-vis")["License-Expression"], "Apache-2.0")
            self.assertEqual(set(metadata("lib-vis").get_all("License-File") or []), {"LICENSE", "NOTICE"})

    def test_version_metadata_agrees(self):
        contract = json.loads((ROOT / "contracts/api.json").read_text())
        component = json.loads((ROOT / "config/component.json").read_text())
        project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
        citation = re.search(r'^version:\s*"?([^"\s]+)"?\s*
        # Independent synthetic input exercising app-robo-perception's
        # documented JSON Frame -> asdict(quality) -> pair_frames interface.
        rgb = Frame("rgb", "synthetic", 100, "rgb", 1, 1, "uint8", [0, 128, 255])
        d = Frame("depth", "synthetic", 105, "depth", 2, 1, "m", [1, 0])
        self.assertEqual(rgb.values, (0, 128, 255))
        quality = asdict(measure_quality(d))
        self.assertEqual(quality, {"valid_fraction": 0.5, "minimum": 1,
                                   "maximum": 1, "mean": 1})
        pairs = pair_frames([rgb], [d], 5)
        self.assertEqual([(b.timestamp_ns - a.timestamp_ns) for a, b in pairs], [5])
        self.assertEqual(pair_frames([rgb], [d], 4), [])
        json.dumps(quality, allow_nan=False)

    def test_pairing_order_ties_and_invalid_inputs(self):
        left = [depth(30), depth(10)]
        right = [depth(31, sensor="r"), depth(11, sensor="r"), depth(9, sensor="r")]
        self.assertEqual([(a.timestamp_ns, b.timestamp_ns)
                          for a, b in pair_frames(left, right, 1)], [(10, 9), (30, 31)])
        self.assertEqual(pair_frames([], right, 1), [])
        for tolerance in (-1, True, 1.5):
            with self.subTest(tolerance=tolerance), self.assertRaises(ValueError):
                pair_frames(left, right, tolerance)
        with self.assertRaises(ValueError):
            pair_frames([depth(10), depth(11, sensor="other")], right, 1)

    def test_frame_owns_immutable_samples(self):
        samples = [1, 0]
        frame = Frame("d", "sim", 0, "depth", 2, 1, "m", samples)
        samples[0] = 9
        self.assertEqual(frame.values, (1, 0))
        for value in (True, -1, 256, 1.5, float("nan")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Frame("rgb", "sim", 0, "rgb", 1, 1, "uint8", (0, 0, value))
, (ROOT / "CITATION.cff").read_text(), re.M)
        state = re.search(r'^source_version:\s*"?([^"\s]+)"?\s*
        # Independent synthetic input exercising app-robo-perception's
        # documented JSON Frame -> asdict(quality) -> pair_frames interface.
        rgb = Frame("rgb", "synthetic", 100, "rgb", 1, 1, "uint8", [0, 128, 255])
        d = Frame("depth", "synthetic", 105, "depth", 2, 1, "m", [1, 0])
        self.assertEqual(rgb.values, (0, 128, 255))
        quality = asdict(measure_quality(d))
        self.assertEqual(quality, {"valid_fraction": 0.5, "minimum": 1,
                                   "maximum": 1, "mean": 1})
        pairs = pair_frames([rgb], [d], 5)
        self.assertEqual([(b.timestamp_ns - a.timestamp_ns) for a, b in pairs], [5])
        self.assertEqual(pair_frames([rgb], [d], 4), [])
        json.dumps(quality, allow_nan=False)

    def test_pairing_order_ties_and_invalid_inputs(self):
        left = [depth(30), depth(10)]
        right = [depth(31, sensor="r"), depth(11, sensor="r"), depth(9, sensor="r")]
        self.assertEqual([(a.timestamp_ns, b.timestamp_ns)
                          for a, b in pair_frames(left, right, 1)], [(10, 9), (30, 31)])
        self.assertEqual(pair_frames([], right, 1), [])
        for tolerance in (-1, True, 1.5):
            with self.subTest(tolerance=tolerance), self.assertRaises(ValueError):
                pair_frames(left, right, tolerance)
        with self.assertRaises(ValueError):
            pair_frames([depth(10), depth(11, sensor="other")], right, 1)

    def test_frame_owns_immutable_samples(self):
        samples = [1, 0]
        frame = Frame("d", "sim", 0, "depth", 2, 1, "m", samples)
        samples[0] = 9
        self.assertEqual(frame.values, (1, 0))
        for value in (True, -1, 256, 1.5, float("nan")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Frame("rgb", "sim", 0, "rgb", 1, 1, "uint8", (0, 0, value))
, (ROOT / "PROJECT_STATE.yaml").read_text(), re.M)
        self.assertIsNotNone(citation)
        self.assertIsNotNone(state)
        self.assertEqual({component["version"], project["version"], citation.group(1),
                          state.group(1)}, {contract["api_version"]})
        self.assertEqual(project["license"], component["license_spdx"])

    def test_offline_consumer_contract(self):
        # Independent synthetic input exercising app-robo-perception's
        # documented JSON Frame -> asdict(quality) -> pair_frames interface.
        rgb = Frame("rgb", "synthetic", 100, "rgb", 1, 1, "uint8", [0, 128, 255])
        d = Frame("depth", "synthetic", 105, "depth", 2, 1, "m", [1, 0])
        self.assertEqual(rgb.values, (0, 128, 255))
        quality = asdict(measure_quality(d))
        self.assertEqual(quality, {"valid_fraction": 0.5, "minimum": 1,
                                   "maximum": 1, "mean": 1})
        pairs = pair_frames([rgb], [d], 5)
        self.assertEqual([(b.timestamp_ns - a.timestamp_ns) for a, b in pairs], [5])
        self.assertEqual(pair_frames([rgb], [d], 4), [])
        json.dumps(quality, allow_nan=False)

    def test_pairing_order_ties_and_invalid_inputs(self):
        left = [depth(30), depth(10)]
        right = [depth(31, sensor="r"), depth(11, sensor="r"), depth(9, sensor="r")]
        self.assertEqual([(a.timestamp_ns, b.timestamp_ns)
                          for a, b in pair_frames(left, right, 1)], [(10, 9), (30, 31)])
        self.assertEqual(pair_frames([], right, 1), [])
        for tolerance in (-1, True, 1.5):
            with self.subTest(tolerance=tolerance), self.assertRaises(ValueError):
                pair_frames(left, right, tolerance)
        with self.assertRaises(ValueError):
            pair_frames([depth(10), depth(11, sensor="other")], right, 1)

    def test_frame_owns_immutable_samples(self):
        samples = [1, 0]
        frame = Frame("d", "sim", 0, "depth", 2, 1, "m", samples)
        samples[0] = 9
        self.assertEqual(frame.values, (1, 0))
        for value in (True, -1, 256, 1.5, float("nan")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Frame("rgb", "sim", 0, "rgb", 1, 1, "uint8", (0, 0, value))
