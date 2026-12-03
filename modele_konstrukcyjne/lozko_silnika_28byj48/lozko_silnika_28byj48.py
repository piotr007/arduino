"""Pionowe, testowe łoże silnika 28BYJ-48 (ścianka na stopie, wał poziomo).

Układ współrzędnych modelu = orientacja druku:
  Z — w górę (stopa leży na stole drukarki),
  Y — oś wału; wał wychodzi z przedniej powierzchni ścianki w stronę +Y,
  X — linia uszu silnika.
Silnik leży ZA ścianką (Y < 0), uszy przylegają do jej tylnej powierzchni,
kołnierz Ø9 przechodzi przez otwór, wał wystaje z przodu.
"""

from datetime import datetime
from pathlib import Path

import cadquery as cq


# --- Silnik 28BYJ-48 (rysunek producenta w test_silnika_28byj48/) ---------
motor_body_diameter = 28.0
motor_ear_spacing = 35.0          # rozstaw otworów w uszach
motor_ear_radius = 3.5            # R3,5 na końcu ucha
motor_shaft_offset = 8.0          # oś wału względem osi puszki
motor_boss_diameter = 9.0         # kołnierz wokół wału, wys. 1,5
motor_shaft_length = 10.0         # od czoła puszki do końca wału

# --- Parametry łoża (mm) ---------------------------------------------------
shaft_height = 30.0               # oś wału nad spodem stopy — dopasuj do śruby
wire_box_up = True                # True: puszka nad wałem, przewody do góry
wall_thickness = 4.0
wall_width = 54.0
wall_margin_above_ears = 12.0     # ile ścianki nad linią uszu
boss_hole_diameter = 10.0         # Ø9 + luz
ear_screw_hole_diameter = 3.4     # M3 przelotowo; nakrętka za uchem silnika
coupler_relief_diameter = 20.0    # podtoczenie z przodu na sprzęgło; 0 = brak
coupler_relief_depth = 1.5
foot_thickness = 4.0
foot_front = 30.0                 # długość stopy przed ścianką
foot_back = 35.0                  # długość stopy za ścianką (pod silnikiem)
foot_hole_diameter = 3.5          # wkręty do deski / M3
gusset_thickness = 4.0
gusset_length = 20.0
tick_depth = 0.6                  # znaczniki 0/90/180/270° wokół wału
tick_width = 0.8

body_center_z = shaft_height + (motor_shaft_offset if wire_box_up
                                else -motor_shaft_offset)
wall_top = body_center_z + wall_margin_above_ears
assert body_center_z - motor_body_diameter / 2 >= foot_thickness + 1.0, (
    "Puszka silnika uderzy w stopę: zwiększ shaft_height"
)
assert wall_width / 2 - gusset_thickness >= (
    motor_ear_spacing / 2 + motor_ear_radius + 0.5
), "Żebra kolidują z uszami silnika: zwiększ wall_width"


def box(x0, x1, y0, y1, z0, z1):
    return (
        cq.Workplane("XY")
        .box(x1 - x0, y1 - y0, z1 - z0, centered=False)
        .translate((x0, y0, z0))
    )


def y_cylinder(x, z, diameter, y0, y1):
    """Walec wzdłuż osi Y od y0 do y1."""
    return (
        cq.Workplane("XZ", origin=(0, y1, 0))
        .center(x, z)
        .circle(diameter / 2)
        .extrude(y1 - y0)
    )


def gusset(x_center, y_from, y_to, height):
    """Trójkątne żebro w płaszczyźnie YZ, oparte na stopie i ściance."""
    return (
        cq.Workplane("YZ", origin=(x_center - gusset_thickness / 2, 0, 0))
        .polyline([
            (y_from, foot_thickness),
            (y_to, foot_thickness),
            (y_from, foot_thickness + height),
        ])
        .close()
        .extrude(gusset_thickness)
    )


half_w = wall_width / 2
foot = box(-half_w, half_w, -wall_thickness - foot_back, foot_front,
           0, foot_thickness)
wall = box(-half_w, half_w, -wall_thickness, 0, 0, wall_top)
bed = foot.union(wall)

gusset_height = wall_top - foot_thickness - 3.0
for side in (-1, 1):
    x = side * (half_w - gusset_thickness / 2)
    bed = bed.union(gusset(x, 0, gusset_length, gusset_height))
    bed = bed.union(gusset(x, -wall_thickness, -wall_thickness - gusset_length,
                           gusset_height))

# Otwór na kołnierz, podtoczenie na sprzęgło i otwory śrub uszu.
bed = bed.cut(y_cylinder(0, shaft_height, boss_hole_diameter,
                         -wall_thickness - 1, 1))
if coupler_relief_diameter > 0:
    bed = bed.cut(y_cylinder(0, shaft_height, coupler_relief_diameter,
                             -coupler_relief_depth, 1))
for side in (-1, 1):
    bed = bed.cut(y_cylinder(side * motor_ear_spacing / 2, body_center_z,
                             ear_screw_hole_diameter, -wall_thickness - 1, 1))

# Znaczniki kąta na przedniej ściance — odniesienie dla taśmy na wale.
tick_r0 = max(coupler_relief_diameter, boss_hole_diameter) / 2 + 1.0
tick_r1 = tick_r0 + 3.5
for dx, dz in ((0, 1), (1, 0), (0, -1), (-1, 0)):
    cx = dx * (tick_r0 + tick_r1) / 2
    cz = shaft_height + dz * (tick_r0 + tick_r1) / 2
    length = tick_r1 - tick_r0
    sx, sz = (tick_width, length) if dx == 0 else (length, tick_width)
    if cz - sz / 2 <= foot_thickness:
        continue
    bed = bed.cut(box(cx - sx / 2, cx + sx / 2, -tick_depth, 1,
                      cz - sz / 2, cz + sz / 2))

# Otwory montażowe stopy.
for x in (-half_w + 6, half_w - 6):
    for y in (-wall_thickness - foot_back + 6, foot_front - 6):
        bed = bed.cut(
            cq.Workplane("XY").center(x, y)
            .circle(foot_hole_diameter / 2).extrude(foot_thickness)
        )

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_dir = Path(__file__).resolve().parents[1] / "stl"
output_dir.mkdir(parents=True, exist_ok=True)
cq.exporters.export(
    bed, str(output_dir / f"lozko_silnika_28byj48_{timestamp}.stl")
)

if "show_object" in globals():
    show_object(bed, name="Łoże 28BYJ-48")
