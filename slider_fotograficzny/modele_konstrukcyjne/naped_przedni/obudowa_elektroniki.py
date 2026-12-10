"""Obudowa L v9: Arduino na tylnej ścianie, wyjście USB-C przez dno. Druk dnem na stole."""

import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import naped_v9 as nm
from eksport_v9 import export

importlib.reload(nm.m)
importlib.reload(nm)
box = export(nm.build_box(), "obudowa_elektroniki")

if "show_object" in globals():
    show_object(box, name="Obudowa elektroniki")
