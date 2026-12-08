import json
import struct
import tempfile
import unittest
from pathlib import Path
from human3d.glb import inspect_glb


def fixture(doc):
    raw = json.dumps(doc).encode()
    raw += b" " * (-len(raw) % 4)
    return struct.pack("<4sII", b"glTF", 2, 20 + len(raw)) + struct.pack("<I4s", len(raw), b"JSON") + raw


class GlbTest(unittest.TestCase):
    def inspect(self, data):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.glb"
            path.write_bytes(data)
            return inspect_glb(path)

    def test_morph_inventory(self):
        doc = {"asset": {"version": "2.0"}, "meshes": [{"primitives": [{"targets": [{"POSITION": 0}]}], "extras": {"targetNames": ["muscle"]}}]}
        self.assertEqual(self.inspect(fixture(doc))["meshes"][0]["morph_count"], 1)

    def test_truncated(self):
        with self.assertRaises(ValueError):
            self.inspect(b"glTF")

    def test_inconsistent_morph_counts(self):
        doc = {"asset": {"version": "2.0"}, "meshes": [{"primitives": [{"targets": [{}]}, {}]}]}
        with self.assertRaises(ValueError):
            self.inspect(fixture(doc))
