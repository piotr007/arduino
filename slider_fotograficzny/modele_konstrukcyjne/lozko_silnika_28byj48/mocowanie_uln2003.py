"""Podstawka pod płytkę sterownika ULN2003 (moduł do 28BYJ-48).

Płytka leży poziomo na czterech słupkach w narożnikach i jest
ustalona narożnymi kątownikami. Krawędzie zostają wolne, bo przy nich są
złącza: 5-pin silnika, IN1–IN4 i zasilanie. Słupki mają otwory pilotowe pod
wkręty M3 (samogwintujące w plastik). Jeśli rozstaw otworów Twojej płytki
jest inny, płytka i tak leży stabilnie na słupkach — wtedy wystarczy ją
docisnąć lub poprawić `board_hole_inset_*` po pomiarze.
"""

from datetime import datetime
from pathlib import Path

import cadquery as cq


# --- Płytka ULN2003 (typowo 35 × 32 mm; ZMIERZ swój egzemplarz) ----------
board_length = 35.0               # X
board_width = 32.0                # Y
board_thickness = 1.6
board_hole_inset_x = 2.5          # środek otworu od krawędzi — ZMIERZ
board_hole_inset_y = 2.5

# --- Parametry podstawki (mm) -----------------------------------------------
fit_clearance = 0.6               # łącznie na wymiar płytki
base_thickness = 3.0
post_height = 5.0                 # miejsce na wystające nóżki THT pod płytką
post_diameter = 6.0
pilot_hole_diameter = 2.6         # M3 wkręcany w plastik
guard_length = 7.0                # ramię narożnego kątownika
guard_wall = 1.6
guard_above_board = 1.5
tab_length = 9.0                  # ucha montażowe po krótkich bokach
mount_hole_diameter = 3.5

pocket_x = board_length + fit_clearance
pocket_y = board_width + fit_clearance
outer_x = pocket_x + 2 * guard_wall
outer_y = pocket_y + 2 * guard_wall
board_bottom = base_thickness + post_height
guard_top = board_bottom + board_thickness + guard_above_board

base = (
    cq.Workplane("XY")
    .box(outer_x + 2 * tab_length, outer_y, base_thickness,
         centered=(True, True, False))
    .edges("|Z").fillet(3.0)
)

for sx in (-1, 1):
    for sy in (-1, 1):
        hx = sx * (board_length / 2 - board_hole_inset_x)
        hy = sy * (board_width / 2 - board_hole_inset_y)
        post = (
            cq.Workplane("XY", origin=(0, 0, base_thickness))
            .center(hx, hy).circle(post_diameter / 2).extrude(post_height)
        )
        base = base.union(post)

        # Kątownik narożny: dwa krótkie ramiona wzdłuż krawędzi płytki.
        cx = sx * (pocket_x / 2 + guard_wall / 2)
        cy = sy * (pocket_y / 2 + guard_wall / 2)
        arm_x = (
            cq.Workplane("XY")
            .box(guard_length + guard_wall, guard_wall, guard_top,
                 centered=(True, True, False))
            .translate((sx * (pocket_x / 2 - guard_length / 2 + guard_wall / 2),
                        cy, 0))
        )
        arm_y = (
            cq.Workplane("XY")
            .box(guard_wall, guard_length + guard_wall, guard_top,
                 centered=(True, True, False))
            .translate((cx,
                        sy * (pocket_y / 2 - guard_length / 2 + guard_wall / 2),
                        0))
        )
        base = base.union(arm_x).union(arm_y)

        base = base.cut(
            cq.Workplane("XY", origin=(0, 0, 1.0))
            .center(hx, hy).circle(pilot_hole_diameter / 2)
            .extrude(base_thickness + post_height)
        )

for sx in (-1, 1):
    base = base.cut(
        cq.Workplane("XY").center(sx * (outer_x / 2 + tab_length / 2), 0)
        .circle(mount_hole_diameter / 2).extrude(base_thickness)
    )

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_dir = Path(__file__).resolve().parents[1] / "stl"
output_dir.mkdir(parents=True, exist_ok=True)
cq.exporters.export(base, str(output_dir / f"mocowanie_uln2003_{timestamp}.stl"))

if "show_object" in globals():
    show_object(base, name="Podstawka ULN2003")
