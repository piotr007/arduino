"""Obudowa elektroniki v8: Arduino UNO R4 WiFi + ULN2003 + SBC-Buck02 + IR.

Korytko z otwartą górą wisi przed czołem prowadnicy pod płytą bazy, która
jest jego pokrywą (4 × M3 w ucha: przednie na ścianach bocznych, tylne
wystające do tyłu). Tylna ściana ma wycięcie U na sprzęgło. Wewnątrz:
ściana silnika z silnikiem i ULN2003 (oba przykręcone do bazy), Arduino na
słupkach przy dnie krawędzią USB-C do przodu (otwory USB-C i DC Arduino
w przedniej ścianie), przetwornica pionowo na wewnętrznej stronie przedniej
ściany (3 słupki, M3 stożkowe od zewnątrz). Gniazdo DC zasilania w lewej
ścianie. Płytka IR (Adafruit 5990) na zewnątrz prawej ściany (grip
aparatu), pochylona o 27°, na 2 × M2,5 (łby w środku obudowy) i dwóch
podpórkach; przewód przez otwór w ścianie. Arduino przykręcone M3 stożkowymi
od spodu + kołek ustalający. Parametry są w `naped_model.py`.

Druk: dnem na stole, bez podpór (ucha, słupki i podpórki mają skosy 45°).
Eksport jest przesunięty tak, żeby dno leżało na Z = 0.
"""

import importlib
import sys
from datetime import datetime
from pathlib import Path

import cadquery as cq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import naped_model as nm  # noqa: E402

importlib.reload(nm)

box = nm.build_box().translate((0, 0, -nm.box_bottom))

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_dir = Path(__file__).resolve().parents[1] / "stl"
output_dir.mkdir(parents=True, exist_ok=True)
cq.exporters.export(box, str(output_dir / f"obudowa_elektroniki_{timestamp}.stl"))

if "show_object" in globals():
    show_object(box, name="Obudowa elektroniki")
