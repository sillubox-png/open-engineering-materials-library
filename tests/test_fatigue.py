import json
import math
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import fatigue


def life(curve, amplitude):
    if curve["type"] == "basquin":
        return (amplitude / curve["coefficient"]) ** (1 / curve["exponent"]) / 2
    points = curve["points"]
    for high, low in zip(points, points[1:]):
        if high["amplitude"] >= amplitude >= low["amplitude"]:
            t = math.log(amplitude / high["amplitude"]) / math.log(low["amplitude"] / high["amplitude"])
            return high["cycles"] * (low["cycles"] / high["cycles"]) ** t
    raise ValueError("Check outside table")


class Fatigue(unittest.TestCase):
    def test_curves(self):
        self.assertEqual(len(fatigue.CURVES), 12)
        self.assertEqual(len({c["series"] for c in fatigue.CURVES.values()}), 9)
        credits = (ROOT / "docs/FATIGUE.md").read_text(encoding="utf-8")
        count = 0
        for key, card in fatigue.CURVES.items():
            self.assertEqual(card["license"], "CC-BY-4.0")
            self.assertIn(card["source"], credits)
            self.assertEqual((card["R"], card["stress_unit"]), (-1, "MPa"))
            for unit, scale in (("Pa", 1e6), ("MPa", 1)):
                curve = fatigue.attach(key, "Test", unit)["params"]["fatigue"]["curve"]
                for stress, expected in card["checks_MPa_cycles"]:
                    self.assertTrue(math.isclose(life(curve, stress * scale), expected, rel_tol=1e-9), key)
                    count += 1
        self.assertEqual(count, 68)

    def test_example(self):
        steps = json.loads((ROOT / "examples/fatigue.json").read_text(encoding="utf-8"))
        self.assertIn(fatigue.attach("FAB110", "Test", "MPa"), steps)
        self.assertEqual(steps[-1]["command"], "results.fatigue")
