"""Baza napędu przedniego v8: płyta-pokrywa z szczękami Arca i ścianą silnika.

Płyta leży na górnej płaszczyźnie jaskółki Arca prowadnicy W-200, szczęki
obejmują jaskółkę od dołu. Bazę wsuwa się od przodu prowadnicy (w stronę
aparatu) aż palce oporowe oprą się o czoło prowadnicy; blokuje ją śruba M4
w lewej szczęce. Przed czołem prowadnicy płyta jest pokrywą obudowy
elektroniki: od spodu wisi ściana silnika 28BYJ-48 (silnik korpusem w dół,
regulacja wysokości ±1,5 mm w owalnych otworach), za nią na słupkach
ULN2003 (M3 stożkowe od góry płyty). Obudowa przykręca się od spodu
4 × M3 przez ucha płyty. Nic nie wystaje ponad płytę. Parametry są
w `naped_model.py`.

Druk: górą płyty na stole (obrót 180° wokół Y), szczęki, ściana silnika
i słupki do góry, bez podpór (skosy jaskółki 45°). Eksport jest przesunięty
tak, żeby góra płyty leżała na Z = 0.
"""

import importlib
import sys
from datetime import datetime
from pathlib import Path

import cadquery as cq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import naped_model as nm  # noqa: E402

importlib.reload(nm)

base = (nm.build_base().rotate((0, 0, 0), (0, 1, 0), 180)
        .translate((0, 0, nm.base_plate)))

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_dir = Path(__file__).resolve().parents[1] / "stl"
output_dir.mkdir(parents=True, exist_ok=True)
cq.exporters.export(base, str(output_dir / f"baza_napedu_{timestamp}.stl"))

if "show_object" in globals():
    show_object(base, name="Baza napędu")
