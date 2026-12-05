"""Przekroje obudowy bocznej płytki IR v9 (`naped_v9.py`) → `widok_oslony_ir_v9.png`.

Tunel na korpusie: gruba ściana zewnętrzna i dno od tylnego lica korpusu
(przy druku leży na stole) do czoła pokrywy; pod dnem klin wzmacnia połączenie
ze ścianą korpusu. Dachem jest płyta bazy. Za
płytką płyta ma wycięcie, a tunel jest otwarty z tyłu — tędy świeci D5.
W ścianie: okienko na odbiornik (stożek Ø6→10), dwa otwory Ø6 na wkrętak
do śrub M2,5 (łby na płytce, nakrętki w gniazdach wewnątrz korpusu) i dwie
śruby M3 do bazy z nakrętkami wsuwanymi od środka tunelu. Kolorowe: baza
(niebieska), korpus (zielony), pokrywa (pomarańczowa); szare: atrapy płytki
IR z JST i odbiornikiem, śrub M2,5 i M3 z nakrętkami; czerwona: oś D5
i kierunki na aparaty.
Uruchamiać środowiskiem CadQuery z katalogu modele_konstrukcyjne:
  $PY naped_przedni/szkice/widok_oslony_ir_v9.py
"""

import math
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
ws.DUMMIES = [v9.dummy_ir_pcb(), v9.dummy_ir_screws(), v9.dummy_mount_screws()]

_, d5_y, d5_z = nm.side_led_point()
pcb_yz = [nm.pcb_point(x, y, 0)[1:] for x, y in
          ((0, 0), (nm.pcb_length, 0), (nm.pcb_length, nm.pcb_width), (0, nm.pcb_width))]
holes_yz = [nm.pcb_point(x, y, 0)[1:] for x, y in nm.pcb_holes]
rx_y, rx_z = v9._ir_rx[1:]
(_, m3_rear), (_, m3_front) = v9.ir_base_screws


def beam(ax):
    """Oś D5 i kierunki na czujniki aparatów (rzut na płaszczyznę YZ)."""
    for el, style, label in ((nm.ir_beam_elevation, "-", "oś D5"),
                             (22.2, ":", "a6000"), (31.5, ":", "a7 II")):
        a = math.radians(el)
        ax.plot([d5_y, d5_y - 30 * math.cos(a)], [d5_z, d5_z + 30 * math.sin(a)],
                color="#d62728", ls=style, lw=1.0)
        ax.text(d5_y - 30 * math.cos(a), d5_z + 30 * math.sin(a), label,
                fontsize=6.5, color="#d62728", ha="right")
    ax.plot([d5_y], [d5_z], "o", color="#d62728", ms=3)


def outline(ax):
    ys, zs = zip(*(pcb_yz + pcb_yz[:1]))
    ax.plot(ys, zs, color="#606060", ls="--", lw=0.8)


fig = plt.figure(figsize=(17, 10.5))
gs = fig.add_gridspec(2, 3)
yz = ((6, 62), (-52, 8), "Y [mm]", "Z [mm]")
xz = ((22, 58), (-52, 8), "X [mm]", "Z [mm]")

x_pcb = v9.xr + nm.ir_standoff + nm.pcb_thickness / 2
ax = fig.add_subplot(gs[0, 0])
ws.draw(ax, "x", x_pcb, f"X = {x_pcb:.1f} (przez płytkę): dach = płyta bazy od Y "
        f"{v9.ir_roof_y0:.0f},\nza nim wycięcie i otwarty tył tunelu — wiązka D5", *yz)
beam(ax)
ax.annotate("", xy=(14, -34), xytext=(14, -42),
            arrowprops=dict(arrowstyle="->", color="k", lw=0.8))
ax.text(15, -40, "druk korpusu: +Y w górę", fontsize=7)

ax = fig.add_subplot(gs[0, 1])
ws.draw(ax, "x", v9.ir_screw_x, f"X = {v9.ir_screw_x:.1f} (oś śrub M3 w ścianie): okienko "
        f"Ø{v9.ir_window_d[0]:.0f}→{v9.ir_window_d[1]:.0f},\notwory Ø{v9.ir_driver_hole:.0f} "
        "na wkrętak; przerywana: obrys płytki", *yz)
outline(ax)
ax.plot([rx_y], [rx_z], "x", color="#d62728", ms=5)
ax.plot(*zip(*holes_yz), "+", color="#d62728", ms=6)

z_nut = -v9.nut_skin - v9.nut_height / 2
ax = fig.add_subplot(gs[0, 2])
ws.draw(ax, "z", z_nut, f"Z = {z_nut:.1f} (z góry): kieszenie nakrętek M3 tunelu\n"
        "(wsuwane od środka tunelu), gniazdo M2,5 w korpusie", (6, 62), (20, 58),
        "Y [mm]", "X [mm]")

for k, (y, what) in enumerate((
        (holes_yz[0][0], "przez górną śrubę M2,5: łeb na płytce,\nnakrętka w gnieździe "
                         "w korpusie (wsuwana od środka)"),
        (rx_y, "przez odbiornik: okienko stożkowe,\ndach z wybraniem nad płytką"),
        (m3_front, "przez przednią śrubę M3: łeb w płycie,\nnakrętka w ścianie tunelu"))):
    ax = fig.add_subplot(gs[1, k])
    ws.draw(ax, "y", y, f"Y = {y:.1f} {what}", *xz)
    if k == 1:
        ax.annotate(f"klin {v9.ir_root_gusset:.0f} × {v9.ir_root_gusset:.0f} mm",
                    xy=(v9.xr + v9.ir_root_gusset / 3,
                        v9.ir_floor_z - v9.wall - v9.ir_root_gusset / 3),
                    xytext=(43, -50), fontsize=8,
                    arrowprops=dict(arrowstyle="->", color="k", lw=0.8))

fig.suptitle("Napęd v9 — obudowa boczna płytki IR (tunel z grubą ścianą, 2 × M3 do bazy, "
             "śruby M2,5 z zewnątrz)", fontsize=12, weight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(HERE / "widok_oslony_ir_v9.png", dpi=100)
print(HERE / "widok_oslony_ir_v9.png")
