"""Arithmetic regression checks; not design or regulatory validation."""
import json
import math
from pathlib import Path
import subprocess
import sys
import unittest
from planning_calculator import land, buffer, capacity, cooling


class PlanningArithmetic(unittest.TestCase):
    def test_source_example_and_density_identity(self):
        r = land(300, 50, 3.8, .65, 1, 2.5, .8, 1.2, 3, 0)
        self.assertEqual(r['rack_count'], 6000)
        self.assertAlmostEqual(r['building_footprint_m2'], 35076.92307692308)
        self.assertAlmostEqual(r['site_ha'], 11.007692307692308)
        self.assertAlmostEqual(r['site_mw_ha'], 10*r['footprint_kw_m2']/r['footprint_multiplier'])

    def test_multistorey_does_not_shrink_external_facilities(self):
        a = land(300, 50, 3.8, .65, 1, 2.5, .8, 1.2, 3, 0)
        b = land(300, 50, 3.8, .65, 2, 2.5, .8, 1.2, 3, 0)
        self.assertEqual(a['building_floor_m2'], b['building_floor_m2'])
        self.assertAlmostEqual(a['building_footprint_m2']/2, b['building_footprint_m2'])
        self.assertAlmostEqual(b['site_m2']-b['building_footprint_m2'], 75000)

    def test_rack_rounding_and_zero_external_land(self):
        r = land(.101, 50, 4, .5, 1, 0, 0, 0, 0, 0)
        self.assertEqual(r['rack_count'], 3)
        self.assertAlmostEqual(r['rack_capacity_mw'], .15)
        self.assertEqual(r['footprint_multiplier'], 1)

    def test_rectangle_geometry(self):
        self.assertAlmostEqual(buffer(1, 1, 10)['ring_ha'], .44)
        self.assertEqual(buffer(1, 1, 0)['outer_ha'], 1)
        self.assertGreater(buffer(8.007692307692308, .75, 50)['ring_ha'], 6.7)

    def test_existing_modes(self):
        self.assertEqual(capacity(20, 1.5, .4, 5)['it_mw'], 600)
        self.assertAlmostEqual(cooling(100, 1.15, .55, 1.15)['thermal_mwc'], 115)

    def test_cli_validation_and_json(self):
        path = str(Path(__file__).with_name('planning_calculator.py'))
        base = [sys.executable, path, 'buffer', '--inner-ha', '1', '--width-length-ratio', '1']
        for bad in ['-1', 'nan', 'inf']:
            p = subprocess.run(base + ['--offset-m', bad], capture_output=True, text=True)
            self.assertNotEqual(p.returncode, 0)
        p = subprocess.run(base + ['--offset-m', '10'], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(p.stdout)['status'], 'CONCEPT_ASSUMPTIONS_NOT_DESIGN')


if __name__ == '__main__':
    unittest.main()
