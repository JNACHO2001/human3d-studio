"""Deterministic surface extraction shared by all morph targets."""


def surface_indices(faces, allowed):
    """Return sorted source vertex IDs, compact faces and retained face IDs."""
    allowed = set(allowed)
    retained = [(i, tuple(face)) for i, face in enumerate(faces)
                if all(v in allowed for v in face)]
    if not retained:
        raise ValueError("No body surface faces")
    if any(len(face) < 3 or len(set(face)) != len(face) for _, face in retained):
        raise ValueError("Invalid surface face")
    ids = sorted({v for _, face in retained for v in face})
    remap = {v: i for i, v in enumerate(ids)}
    return ids, [tuple(remap[v] for v in face) for _, face in retained], [i for i, _ in retained]
