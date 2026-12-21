"""Numerical checks for Trading Fee Calculator."""

import runpy
import unittest
from decimal import Decimal as D
from pathlib import Path

EXAMPLE = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/example.py")
)


class ExampleTest(unittest.TestCase):
    def test_schedules(self):
        compare = EXAMPLE["compare"]
        self.assertEqual(
            compare(100, D("100.20"), 10),
            {
                "Benchmark": (D("2.002"), D("-0.002")),
                "Fair Fixed": (D("0.06006"), D("1.93994")),
                "Fair PnL": (D(".04"), D("1.96")),
            },
        )
        self.assertEqual(compare(100, 99, 10)["Fair PnL"], (0, -10))
        self.assertEqual(
            compare(100, 101, 1, "taker")["Fair PnL"], (D(".06"), D(".94"))
        )
        self.assertEqual(compare(100, 100, 1, "taker")["Fair Fixed"][0], D(".024"))
