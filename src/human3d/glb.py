"""Minimal GLB 2 container and morph inventory; not a full glTF validator."""
import json
import struct
from pathlib import Path


def inspect_glb(path):
    data = Path(path).read_bytes()
    if len(data) < 20:
        raise ValueError("Truncated GLB")
    magic, version, length = struct.unpack_from("<4sII", data)
    if magic != b"glTF" or version != 2 or length != len(data):
        raise ValueError("Invalid GLB header")
    offset = 12
    chunks = []
    while offset < length:
        if offset + 8 > length:
            raise ValueError("Truncated chunk header")
        size, kind = struct.unpack_from("<I4s", data, offset)
        offset += 8
        if size % 4 or offset + size > length:
            raise ValueError("Invalid chunk length")
        chunks.append((kind, data[offset:offset + size]))
        offset += size
    if not chunks or chunks[0][0] != b"JSON":
        raise ValueError("Missing first JSON chunk")
    document = json.loads(chunks[0][1].decode("utf-8"))
    if document.get("asset", {}).get("version") != "2.0":
        raise ValueError("Expected glTF 2.0")
    meshes = []
    for mesh in document.get("meshes", []):
        primitives = mesh.get("primitives", [])
        if not primitives:
            raise ValueError("Empty mesh")
        counts = {len(p.get("targets", [])) for p in primitives}
        if len(counts) != 1:
            raise ValueError("Inconsistent primitive morph counts")
        count = counts.pop()
        names = mesh.get("extras", {}).get("targetNames")
        if names is not None and (not isinstance(names, list) or len(names) != count):
            raise ValueError("Invalid morph names")
        if "weights" in mesh and len(mesh["weights"]) != count:
            raise ValueError("Invalid morph weights")
        meshes.append({"name": mesh.get("name"), "morph_count": count,
                       "morph_names": names, "weights": mesh.get("weights")})
    if not meshes:
        raise ValueError("No exported meshes")
    return {"bytes": length, "meshes": meshes}
