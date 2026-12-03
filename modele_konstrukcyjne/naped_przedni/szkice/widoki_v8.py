"""Przekroje złożenia v8 liczone z modelu (`naped_model.py`) → `widoki_v8.png`.

Kolorowe: baza (niebieska) i obudowa (zielona); szare: atrapy (prowadnica,
płytka statywowa z zaciskiem głowicy, sprzęgło, silnik, elektronika, IR).
Czerwona przerywana: oś świecenia D5 rzutowana na płaszczyznę widoku,
punkty: czujniki pilota a6000 (●) i a7 II (■).
Uruchamiać środowiskiem CadQuery (trwa ok. 1–2 min).
"""

import sys
from pathlib import Path

import cadquery as cq
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.collections import LineCollection, PolyCollection  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import naped_model as nm  # noqa: E402

PARTS = {"baza": (nm.build_base(), "#4682c8"),
         "obudowa": (nm.build_box(), "#5aaa5a")}
DUMMIES = [nm.dummy_rail(), nm.dummy_tripod_plate(), nm.dummy_tripod_clamp(),
           nm.dummy_screw(), nm.dummy_coupler(), nm.dummy_motor(),
           nm.dummy_motor_nuts(), nm.dummy_arduino(), nm.dummy_uln(),
           nm.dummy_ir_pcb(), nm.dummy_ir_screws(), nm.dummy_buck(),
           nm.dummy_buck_nuts(), nm.dummy_dc_jack(), nm.dummy_dupont()]
AXES = {"x": (1, 2), "y": (0, 2), "z": (1, 0)}     # osie rysunku (poziom, pion)
NORMALS = {"x": (1, 0, 0), "y": (0, 1, 0), "z": (0, 0, 1)}


def section(wp, axis, value):
    n = cq.Vector(*NORMALS[axis])
    plane = cq.Face.makePlane(1000, 1000, n * value, n)
    i, j = AXES[axis]
    tris, edges = [], []
    for solid in wp.solids().vals():
        try:
            cut = solid.intersect(plane)
        except Exception:
            continue
        for face in cut.Faces():
            vs, idx = face.tessellate(0.05)
            pts = [v.toTuple() for v in vs]
            tris += [[(pts[k][i], pts[k][j]) for k in t] for t in idx]
            for e in face.Edges():
                p = [e.positionAt(t / 30).toTuple() for t in range(31)]
                edges.append([(q[i], q[j]) for q in p])
    return tris, edges


def draw(ax, axis, value, title, xlim, ylim):
    for wp in DUMMIES:
        tris, edges = section(wp, axis, value)
        ax.add_collection(PolyCollection(tris, fc="#c8c8c8", ec="none", alpha=0.6))
        ax.add_collection(LineCollection(edges, colors="#707070", lw=0.5))
    for wp, color in PARTS.values():
        tris, edges = section(wp, axis, value)
        ax.add_collection(PolyCollection(tris, fc=color, ec="none", alpha=0.9))
        ax.add_collection(LineCollection(edges, colors="k", lw=0.6))
    ax.set_title(title, fontsize=9)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    if axis == "z":
        ax.invert_yaxis()            # widok z góry: +X (grip, IR) w dół
    ax.set_aspect("equal")
    ax.grid(alpha=0.25)
    ax.tick_params(labelsize=7)


def beam(ax, i, j, length=230.0):
    c = nm.side_led_point()
    d = nm.ir_beam()
    ax.plot([c[i], c[i] + d[i] * length], [c[j], c[j] + d[j] * length],
            ls="--", color="#d62728", lw=1.0)
    for name, p in nm.camera_sensors.items():
        ax.plot(p[i], p[j], "o" if name == "a6000" else "s", color="#d62728", ms=4)


fig = plt.figure(figsize=(17, 12))
gs = fig.add_gridspec(3, 4, height_ratios=[1.0, 1.0, 1.0])

ax = fig.add_subplot(gs[0, :])
draw(ax, "x", 0.0, "Z boku, przekrój X = 0 (oś śruby); IR rzutowane z X ≈ 39",
     (-170, 120), (-70, 105))
beam(ax, 1, 2)
ax.set_xlabel("Y [mm]  (→ obiektyw / obiekt)", fontsize=8)
ax.set_ylabel("Z [mm]", fontsize=8)
for y, z, t in [(-30, 8, "płyta + szczęki Arca"), (15, -30, "sprzęgło"),
                (41, 12, "silnik"), (66, 10, "ULN2003"),
                (100, 22, "przetwornica"), (70, -50, "Arduino"),
                (-100, -18, "prowadnica W-200"), (-20, -50, "płytka + zacisk statywu")]:
    ax.text(y, z, t, fontsize=7, ha="center",
            bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.75))

ax = fig.add_subplot(gs[1, :2])
draw(ax, "z", -10.0, "Z góry, przekrój Z = −10 (+X = prawa zza aparatu, w dół)",
     (-75, 120), (-50, 50))
beam(ax, 1, 0)
ax.set_xlabel("Y [mm]", fontsize=8)
ax.set_ylabel("X [mm]", fontsize=8)

ax = fig.add_subplot(gs[1, 2])
draw(ax, "y", -30.0, "Y = −30: szczęki Arca\n(patrząc zza aparatu)", (-35, 35), (-48, 8))
ax = fig.add_subplot(gs[1, 3])
draw(ax, "x", 37.5, "X = 37,5: płytka IR (27°)\nna prawej ścianie", (15, 112), (-35, 8))

for k, (y, title) in enumerate([(30.0, "Y = 30: ściana silnika"),
                                (70.0, "Y = 70: ULN2003, gniazdo DC"),
                                (105.0, "Y = 105: przetwornica"),
                                (45.0, "Y = 45: silnik")]):
    ax = fig.add_subplot(gs[2, k])
    draw(ax, "y", y, title, (-45, 45), (-68, 8))

fig.suptitle("Napęd przedni v8 — przekroje modelu (wymiary w mm)", fontsize=12,
             weight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.97))
fig.savefig(HERE / "widoki_v8.png", dpi=100)
print(HERE / "widoki_v8.png")
