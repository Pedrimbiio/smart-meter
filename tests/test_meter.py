import unittest

from smart_meter.meter import Store, simulate_reading


class MeterTest(unittest.TestCase):
    def test_energy_matches_power(self):
        v, a, kwh = simulate_reading(3600)
        self.assertAlmostEqual(kwh, v * a / 1000)

    def test_total(self):
        s = Store(":memory:")
        s.add(230, 1, 0.5)
        s.add(230, 1, 0.25)
        self.assertEqual(s.total_kwh(), 0.75)


if __name__ == "__main__":
    unittest.main()
