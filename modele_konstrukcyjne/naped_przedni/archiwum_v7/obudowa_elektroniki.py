"""Obudowa elektroniki pod bazą napędu: Arduino UNO R4 WiFi + ULN2003
+ przetwornica SBC-Buck02.

Korytko z otwartą górą; pokrywą jest spód bazy. Arduino leży na słupkach
krawędzią USB-C do przodu (otwory na USB-C i gniazdo DC Arduino w przedniej
ścianie). Za Arduino leży ULN2003, odsunięty od prawej ściany. Przetwornica
jest przykręcona wysoko do lewej ściany, długim bokiem wzdłuż obudowy, od
tylnej ściany nad tylny koniec Arduino, zaciskiem do przodu. Ma 3 słupki
na ścianie (od spodu skos 45°). Arduino i ULN są przykręcone śrubami M3
z łbem stożkowym od spodu, a przetwornica takimi samymi śrubami od zewnątrz
lewej ściany (pogłębienia 90°, nakrętki od strony płytek). Przy złączu
D8–D13 Arduino zamiast śruby jest kołek ustalający. W lewej ścianie jest też
otwór na przykręcane gniazdo DC zasilania. Przewody silnika i IR wchodzą od
góry przez otwory w bazie. Parametry są w `naped_model.py`.

Druk: dnem na stole, bez podpór (ucha, pogłębienia i słupki przetwornicy
mają skosy 45°).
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
