"""Wspólny eksport jednej części v9 w orientacji druku."""
from datetime import datetime
from pathlib import Path

import cadquery as cq


def export(part, name):
    solids = part.solids().vals()
    if len(solids) != 1 or not solids[0].isValid():
        raise ValueError(f"{name}: niepoprawna bryła, STL nie został zapisany")
    bed = part.translate((0, 0, -solids[0].BoundingBox().zmin))
    out = Path(__file__).resolve().parents[1] / "stl"
    out.mkdir(exist_ok=True)
    path = out / f"{name}_v9_{datetime.now():%Y%m%d_%H%M%S}.stl"
    cq.exporters.export(bed, str(path))
    print(path)
    return bed
