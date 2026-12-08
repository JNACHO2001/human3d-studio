import unittest
from human3d.topology import surface_indices


class SurfaceTest(unittest.TestCase):
    def test_remap(self):
        ids, faces, retained = surface_indices([(2, 5, 9), (2, 9, 10), (9, 5, 11)], {2, 5, 9, 11})
        self.assertEqual(ids, [2, 5, 9, 11])
        self.assertEqual(faces, [(0, 1, 2), (2, 1, 3)])
        self.assertEqual(retained, [0, 2])
        morph = [i * 2 for i in range(12)]
        self.assertEqual([morph[i] for i in ids], [4, 10, 18, 22])

    def test_empty(self):
        with self.assertRaises(ValueError):
            surface_indices([(0, 1, 2)], {0})

    def test_degenerate(self):
        with self.assertRaises(ValueError):
            surface_indices([(0, 0, 1)], {0, 1})
