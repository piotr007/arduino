"""Boczny uchwyt nadajnika/odbiornika IR Adafruit 5990, skręcony o 45°.

Układ współrzędnych modelu = orientacja druku (podstawa na stole):
  Y — oś prowadnicy; obiektyw aparatu patrzy w stronę +Y,
  X — w bok; dodatnie X = prawa strona patrząc zza aparatu (grip a6000),
  Z — w górę.
Początek układu leży w połowie między otworami montażowymi podstawy.
Płetwa z płytką stoi z boku (X = lateral_offset), przed gripem aparatu.
Przód płytki (diody, odbiornik) patrzy do tyłu i do środka, na przód gripu.
Gniazdo JST jest na dole, więc przewód schodzi wzdłuż płetwy do podstawy.
"""

from datetime import datetime
from pathlib import Path

import cadquery as cq


# --- Płytka Adafruit 5990 (plik Eagle .brd z repozytorium Adafruit) -------
pcb_length = 25.4                 # oś X płytki (gniazdo JST przy x = 0)
pcb_width = 17.78                 # oś Y płytki
pcb_thickness = 1.6
pcb_holes = [(22.733, 2.921), (22.86, 15.24)]   # M2,5, tylko po stronie diody
pcb_rest_pads = [(2.0, 3.6), (2.0, 14.2)]       # podparcie bez otworu przy JST

# --- Parametry uchwytu (mm) -------------------------------------------------
side = "prawa"                    # "prawa" (grip a6000) albo "lewa" (lustro)
face_angle = 45.0                 # 0° = płytka patrzy prosto do tyłu (−Y)
lateral_offset = 30.0             # od środka otworów do osi płetwy, w bok
pcb_center_height = 45.0          # środek płytki nad spodem podstawy
base_thickness = 5.0
tab_width = 22.0
mount_hole_spacing = 16.0         # 2 × M3 wzdłuż X
mount_hole_diameter = 3.4
fin_thickness = 4.0
fin_margin = 3.0                  # płetwa szersza od płytki o tyle z każdej strony
fin_margin_top = 2.0
standoff_height = 3.0             # odstęp płytki od płetwy (lut pod spodem)
standoff_diameter = 5.5
rest_pad_diameter = 3.5
pilot_hole_diameter = 2.2         # M2,5 wkręcany w plastik
rib_thickness = 4.0
rib_depth = 25.0
tie_slot_width = 1.8              # szczeliny na opaskę przewodu pod płytką
tie_slot_height = 4.0
tie_slot_spacing = 10.0
tie_slot_below_pcb = 8.0

pcb_bottom = pcb_center_height - pcb_length / 2
fin_width = pcb_width + 2 * fin_margin
fin_top = pcb_bottom + pcb_length + fin_margin_top
assert pcb_bottom - tie_slot_below_pcb - tie_slot_height / 2 > base_thickness + 2, (
    "Za nisko: zwiększ pcb_center_height"
)


def pcb_to_local(px, py):
    """Współrzędne płytki (Eagle) -> płaszczyzna przodu płetwy (x, z).

    Widok od przodu płytki: oś X płytki idzie w górę, oś Y w lewo.
    """
    return -(py - pcb_width / 2), pcb_bottom + px


def standoff(px, py, diameter):
    x, z = pcb_to_local(px, py)
    # Płaszczyzna XZ wyciąga bryłę w −Y: od y = 0,5 (w płetwie) do −standoff.
    return (
        cq.Workplane("XZ", origin=(0, 0.5, 0)).center(x, z)
        .circle(diameter / 2).extrude(standoff_height + 0.5)
    )


# Lokalny układ płetwy: przód płetwy w płaszczyźnie y = 0, normalna −Y.
fin = (
    cq.Workplane("XY")
    .box(fin_width, fin_thickness, fin_top, centered=(True, False, False))
)
rib = (
    cq.Workplane("YZ", origin=(-rib_thickness / 2, 0, 0))
    .polyline([
        (fin_thickness - 0.1, 0),
        (fin_thickness + rib_depth, 0),
        (fin_thickness - 0.1, fin_top - 4.0),
    ])
    .close()
    .extrude(rib_thickness)
)
pad = (
    cq.Workplane("XY")
    .box(fin_width + 6, rib_depth + fin_thickness + 8, base_thickness,
         centered=(True, False, False))
    .translate((0, -6, 0))
    .edges("|Z").fillet(3.0)
)
holder = fin.union(rib).union(pad)

for px, py in pcb_holes:
    holder = holder.union(standoff(px, py, standoff_diameter))
for px, py in pcb_rest_pads:
    holder = holder.union(standoff(px, py, rest_pad_diameter))
for px, py in pcb_holes:
    x, z = pcb_to_local(px, py)
    holder = holder.cut(
        cq.Workplane("XZ", origin=(0, fin_thickness + 0.1, 0)).center(x, z)
        .circle(pilot_hole_diameter / 2)
        .extrude(fin_thickness + standoff_height + 0.2)
    )

tie_z = pcb_bottom - tie_slot_below_pcb
for sx in (-1, 1):
    holder = holder.cut(
        cq.Workplane("XY")
        .box(tie_slot_width, fin_thickness + 2, tie_slot_height)
        .translate((sx * tie_slot_spacing / 2, fin_thickness / 2, tie_z))
    )

# Obrót: normalna przodu (0, −1) -> (−sin a, −cos a), czyli do tyłu i do środka.
holder = holder.rotate((0, 0, 0), (0, 0, 1), -face_angle).translate(
    (lateral_offset, 0, 0)
)

tab_start = -mount_hole_spacing / 2 - 8.0
tab = (
    cq.Workplane("XY")
    .box(lateral_offset - tab_start, tab_width, base_thickness,
         centered=(False, True, False))
    .translate((tab_start, 0, 0))
    .edges("|Z").fillet(3.0)
)
holder = holder.union(tab)
for x in (-mount_hole_spacing / 2, mount_hole_spacing / 2):
    holder = holder.cut(
        cq.Workplane("XY").center(x, 0)
        .circle(mount_hole_diameter / 2).extrude(base_thickness)
    )

if side == "lewa":
    holder = holder.mirror("YZ")

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_dir = Path(__file__).resolve().parents[1] / "stl"
output_dir.mkdir(parents=True, exist_ok=True)
cq.exporters.export(
    holder, str(output_dir / f"mocowanie_ir_5990_{side}_{timestamp}.stl")
)

if "show_object" in globals():
    show_object(holder, name="Uchwyt IR Adafruit 5990")
