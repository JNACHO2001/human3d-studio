import unittest
from human3d.parameters import BodyParameters


class ParametersTest(unittest.TestCase):
    def test_defaults(self):
        self.assertEqual(BodyParameters().height_m, 1.7)

    def test_boundaries(self):
        self.assertEqual(BodyParameters(body_volume=0, muscularity=1).muscularity, 1)

    def test_invalid(self):
        for value in (-0.1, 1.1, float('nan'), float('inf'), True, '0.5'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                BodyParameters(body_volume=value)

    def test_height(self):
        self.assertEqual(BodyParameters(height_cm=180).height_m, 1.8)
        with self.assertRaises(ValueError):
            BodyParameters(height_cm=0)
