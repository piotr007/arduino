"""Baza napędu przedniego: wsuwany rowek Arca + ściana silnika 28BYJ-48.

Baza nasuwa się od tyłu na przedni koniec prowadnicy W-200 aż do progu.
Za progiem jest wnęka na sprzęgło, potem ściana z silnikiem. Od spodu
przykręca się obudowę elektroniki (4 × M3 przez ucha). Na prawym uchu stoi
uchwyt IR. Parametry są w `naped_model.py`.

Druk: płyta na stole, rowek do góry, bez podpór. Eksport jest przesunięty
tak, żeby spód płyty leżał na Z = 0.
"""

import importlib
import sys
from datetime import datetime
from pathlib import Path

import cadquery as cq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import naped_model as nm  # noqa: E402

importlib.reload(nm)

base = nm.build_base().translate((0, 0, nm.base_plate))

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_dir = Path(__file__).resolve().parents[1] / "stl"
output_dir.mkdir(parents=True, exist_ok=True)
cq.exporters.export(base, str(output_dir / f"baza_napedu_{timestamp}.stl"))

if "show_object" in globals():
    show_object(base, name="Baza napędu")
