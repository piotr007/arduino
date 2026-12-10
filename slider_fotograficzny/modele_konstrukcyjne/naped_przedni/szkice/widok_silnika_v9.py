"""Przekroje mocowania silnika v9 (`naped_v9.py`) → `widok_silnika_v9.png`.

Silnik wpuszczony w ścianę: korpus przez wycięcie U, uszy przykręcone od
strony sprzęgła, nakrętki za ścianą trzymane uskokami. Kolorowe: baza
(niebieska), obudowa (zielona); szare: atrapy (prowadnica, czop śruby,
sprzęgło, silnik, śruby i nakrętki uszu).
Uruchamiać środowiskiem CadQuery z katalogu modele_konstrukcyjne:
  $PY naped_przedni/szkice/widok_silnika_v9.py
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
import naped_v9 as v9  # noqa: E402

PARTS = [(v9.build_base(), "#4682c8"), (v9.build_box(), "#5aaa5a")]
DUMMIES = [nm.dummy_rail(), nm.dummy_tripod_clamp(), nm.dummy_screw(),
           v9.dummy_coupler(), v9.dummy_motor(), v9.dummy_motor_screws()]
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


def draw(ax, axis, value, title, xlim, ylim, xlabel, ylabel):
    for wp in DUMMIES:
        tris, edges = section(wp, axis, value)
        ax.add_collection(PolyCollection(tris, fc="#c8c8c8", ec="none", alpha=0.7))
        ax.add_collection(LineCollection(edges, colors="#606060", lw=0.5))
    for wp, color in PARTS:
        tris, edges = section(wp, axis, value)
        ax.add_collection(PolyCollection(tris, fc=color, ec="none", alpha=0.85))
        ax.add_collection(LineCollection(edges, colors="k", lw=0.6))
    ax.set_title(title, fontsize=9)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    if axis == "z":
        ax.invert_yaxis()            # widok z góry: +X (grip) w dół
    ax.set_aspect("equal")
    ax.grid(alpha=0.25)
    ax.tick_params(labelsize=7)
    ax.set_xlabel(xlabel, fontsize=8)
    ax.set_ylabel(ylabel, fontsize=8)


def mark_y(ax, ys, top, bottom):
    for k, (y, label) in enumerate(ys):
        ax.axvline(y, color="#d62728", lw=0.6, ls="--")
        ax.text(y, top if k % 2 == 0 else bottom, label, fontsize=6.5,
                color="#d62728", rotation=90, ha="right",
                va="top" if k % 2 == 0 else "bottom")


Y_MARKS = [(0.0, "czoło prowadnicy 0"),
           (v9.coupler_y0, f"sprzęgło {v9.coupler_y0:.1f}"),
           (v9.shaft_tip_y, f"koniec wałka {v9.shaft_tip_y:.1f}"),
           (v9.coupler_y1, f"{v9.coupler_y1:.1f}"),
           (v9.motor_face_y, f"uszy {v9.motor_face_y:.1f}"),
           (v9.wall_y1, f"ściana {v9.wall_y0:.0f}…{v9.wall_y1:.0f}")]

def main():
    fig = plt.figure(figsize=(16, 11))
    gs = fig.add_gridspec(2, 3)

    ax = fig.add_subplot(gs[0, :2])
    draw(ax, "x", 0.0, "Z boku, przekrój X = 0 (oś śruby i wałka)",
         (-20, 62), (-40, 8), "Y [mm]  (→ obiektyw)", "Z [mm]")
    mark_y(ax, Y_MARKS, 7, -39)

    ax = fig.add_subplot(gs[0, 2])
    draw(ax, "x", v9.ear_x, f"X = {v9.ear_x:.1f}: śruba ucha\n(łeb ← ucho | noga | nakrętka → uskok)",
         (15, 50), (-30, 6), "Y [mm]", "Z [mm]")

    ax = fig.add_subplot(gs[1, 0])
    draw(ax, "z", v9.m.motor_body_z + 1.0,
         f"Z góry, przekrój Z = {v9.m.motor_body_z + 1.0:.0f} (śruby uszu)",
         (-5, 50), (-30, 30), "Y [mm]", "X [mm]")
    mark_y(ax, Y_MARKS[1:], -29, 29)

    ax = fig.add_subplot(gs[1, 1])
    draw(ax, "y", (v9.wall_y0 + v9.wall_y1) / 2,
         f"Y = {(v9.wall_y0 + v9.wall_y1) / 2:.0f}: nogi ściany, korpus w wycięciu U\n"
         "(patrząc od obiektywu)", (-30, 30), (-40, 8), "X [mm]", "Z [mm]")

    ax = fig.add_subplot(gs[1, 2])
    y_nut = v9.wall_y1 + v9.nut_height / 2
    draw(ax, "y", y_nut, f"Y = {y_nut:.1f}: nakrętki przy uskokach",
         (-30, 30), (-40, 8), "X [mm]", "Z [mm]")

    fig.suptitle(
        f"Napęd v9 — silnik wpuszczony w ścianę: wałek w sprzęgle "
        f"{v9.coupler_y1 - v9.shaft_tip_y:.1f} mm, czop śruby "
        f"{nm.screw_stub - v9.coupler_y0:.1f} mm, luz osiowy "
        f"{v9.coupler_play / 2:.1f} + {v9.coupler_play / 2:.1f} mm",
        fontsize=12, weight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(HERE / "widok_silnika_v9.png", dpi=100)
    print(HERE / "widok_silnika_v9.png")


if __name__ == "__main__":
    main()
