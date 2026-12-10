"""Pokrywa przednia v9 z mocowaniami ULN2003 i SBC-Buck02, licem na stole."""
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import naped_v9 as nm
from eksport_v9 import export

importlib.reload(nm.m)
importlib.reload(nm)
lid = export(nm.build_lid().rotate((0, 0, 0), (1, 0, 0), -90), "pokrywa_elektroniki")

if "show_object" in globals():
    show_object(lid, name="Pokrywa elektroniki")
