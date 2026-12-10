"""Baza v9: sprawdzone szczęki v8, ściana z silnikiem wpuszczonym (wycięcie U,
uszy od strony sprzęgła, nakrętki trzymane uskokami). Druk górą płyty na stole."""

import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import naped_v9 as nm
from eksport_v9 import export

importlib.reload(nm.m)
importlib.reload(nm)
base = export(nm.build_base().rotate((0, 0, 0), (0, 1, 0), 180), "baza_napedu")

if "show_object" in globals():
    show_object(base, name="Baza napędu")
