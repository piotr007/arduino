"""Przekroje mocowań śrubowych v9 (`naped_v9.py`) → `widok_sruby_v9.png`.

Nylonowe śruby krzyżowe z łbem soczewkowym: kieszenie nakrętek M3
w łącznikach korpusu (baza ↔ korpus, pokrywa ↔ korpus) i w ścianie tunelu IR
(dwie śruby tunel ↔ baza), wybrania łbów w płycie bazy i blokada Arca M5
w lewej szczęce. Kolorowe: baza (niebieska), korpus
(zielony), pokrywa (pomarańczowa); szare: atrapy śrub, nakrętek i prowadnicy.
Uruchamiać środowiskiem CadQuery z katalogu modele_konstrukcyjne:
  $PY naped_przedni/szkice/widok_sruby_v9.py
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import naped_model as nm  # noqa: E402
import naped_v9 as v9  # noqa: E402
import widok_silnika_v9 as ws  # noqa: E402  (section/draw, ten sam styl)

ws.PARTS = [(v9.build_base(), "#4682c8"), (v9.build_box(), "#5aaa5a"),
            (v9.build_lid(), "#f0a02d")]
ws.DUMMIES = [nm.dummy_rail(), v9.dummy_mount_screws(), v9.dummy_lock_screw(),
              v9.dummy_ir_screws()]

fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(2, 3)

z_nut = -v9.nut_skin - v9.nut_height / 2
ax = fig.add_subplot(gs[0, :2])
ws.draw(ax, "z", z_nut, f"Z góry, Z = {z_nut:.1f}: nakrętki łączników bazy "
        "i tunelu IR (wsuwane od środka w X)", (8, 60), (-46, 56), "Y [mm]", "X [mm]")

y_nut = v9.lid_in - v9.nut_skin - v9.nut_height / 2
ax = fig.add_subplot(gs[0, 2])
ws.draw(ax, "y", y_nut, f"Y = {y_nut:.1f}: nakrętki łączników pokrywy\n"
        "(wsuwane w Z od strony środka)", (-46, 56), (-112, 2), "X [mm]", "Z [mm]")

x0, y0 = v9.base_mounts[0]
ax = fig.add_subplot(gs[1, 0])
ws.draw(ax, "x", x0, f"X = {x0:.1f}: łącznik bazy — łeb w wybraniu,\n"
        "nakrętka pod 2,8 mm materiału", (20, 58), (-14, 7), "Y [mm]", "Z [mm]")

x1, z1 = v9.lid_mounts[0]
ax = fig.add_subplot(gs[1, 1])
ws.draw(ax, "x", x1, f"X = {x1:.1f}: łączniki pokrywy (górny i dolny)",
        (40, 64), (-112, -14), "Y [mm]", "Z [mm]")

ax = fig.add_subplot(gs[1, 2])
ws.draw(ax, "y", nm.lock_screw_y, f"Y = {nm.lock_screw_y:.0f}: blokada Arca M5 × 20\n"
        "(nakrętka w kieszeni lewej szczęki)", (-48, 0), (-16, 8), "X [mm]", "Z [mm]")

fig.suptitle("Napęd v9 — nylonowe śruby krzyżowe z łbem soczewkowym, nakrętki "
             "w kieszeniach, blokada Arca M5", fontsize=12, weight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(HERE / "widok_sruby_v9.png", dpi=100)
print(HERE / "widok_sruby_v9.png")
