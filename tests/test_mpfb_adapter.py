import unittest
from human3d.mpfb_adapter import macro_parameters
from human3d.parameters import BodyParameters


class MacroMappingTest(unittest.TestCase):
    def test_maps_verified_macros(self):
        defaults = {"weight": 0.5, "muscle": 0.5, "age": 0.5}
        result = macro_parameters(BodyParameters(body_volume=0.2, muscularity=0.8), defaults)
        self.assertEqual(result, {"weight": 0.2, "muscle": 0.8, "age": 0.5})
        self.assertEqual(defaults["weight"], 0.5)

    def test_rejects_unimplemented_region(self):
        with self.assertRaises(NotImplementedError):
            macro_parameters(BodyParameters(abdomen=0.8), {})
