"""Uchwyt IR Adafruit 5990 przy napędzie przednim.

Klin stoi na prawym uchu bazy, obok wnęki sprzęgła. Płytka leży długim
bokiem w płaszczyźnie pionowej wzdłuż Y: dioda boczna D5 jest u góry z tyłu
i świeci do tyłu i lekko w górę (30° do prowadnicy) na przód gripu aparatu.
Gniazdo JST jest nisko z przodu; kabel biegnie krytym kanałem w spodzie
uchwytu do przepustu w bazie i dalej do obudowy. Płytka: 2 × M2,5 od tyłu
klina, łby w gniazdach prostopadłych do osi śrub, nakrętki na przodzie.
Mocowanie uchwytu: 2 × M3 od spodu bazy.
Parametry są w `naped_model.py` (sekcja „Uchwyt IR”).

Druk: stopka na stole, bez podpór (model już leży na Z = 0).
"""

import importlib
import sys
from datetime import datetime
from pathlib import Path

import cadquery as cq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import naped_model as nm  # noqa: E402

importlib.reload(nm)

holder = nm.build_ir_holder()

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_dir = Path(__file__).resolve().parents[1] / "stl"
output_dir.mkdir(parents=True, exist_ok=True)
cq.exporters.export(holder, str(output_dir / f"uchwyt_ir_przedni_{timestamp}.stl"))

if "show_object" in globals():
    show_object(holder, name="Uchwyt IR przedni")
