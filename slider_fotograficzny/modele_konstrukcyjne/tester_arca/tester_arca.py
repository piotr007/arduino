"""Kupony kalibracyjne żeńskiego profilu Arca-Swiss (wsuwane na prowadnicę).

Każdy kupon to krótki odcinek „szczęki”: dno + dwie wargi 45°, które
obejmują jaskółczy ogon prowadnicy (najszerszy przy spodzie, skosy do góry).
Kupony różnią się tylko szerokością rowka przy dnie. Na górnym czole każdego
jest wygrawerowana ta szerokość (np. „38.4”). Wsuwaj je kolejno na koniec
prowadnicy i wybierz najwęższy, który przesuwa się bez luzu i bez siłowania.

Druk: kupony stoją na czole (profil w płaszczyźnie stołu, długość w osi Z).
Wtedy przekrój jest najdokładniejszy, a skosy nie są nawisami. Przy stole
jest podcięcie kompensujące „stopę słonia”, aby pierwsze warstwy nie
zwężały rowka.
"""

from datetime import datetime
from pathlib import Path

import cadquery as cq


# --- Profil prowadnicy (wartości nominalne; ZMIERZ W-200 suwmiarką) --------
rail_width = 38.0                 # przy spodzie, w najszerszym miejscu
rail_land_height = 1.9            # pionowy pas od spodu do początku skosu
bevel_angle = 45.0                # tylko 45° — patrz README
lip_cover = 2.0                   # wysokość skosu obejmowana przez wargę;
                                  # musi być <= rzeczywistej wysokości skosu
lip_top_thickness = 1.5           # pionowy grzbiet wargi nad skosem

# --- Seria kuponów (mm) -----------------------------------------------------
clearances = [0.0, 0.2, 0.4, 0.6, 0.8]   # dodatek do rail_width (łącznie)
coupon_length = 12.0
floor_thickness = 5.0
jaw_wall = 5.0
coupon_gap = 6.0
elephant_relief = 0.3             # poszerzenie rowka przy stole (na stronę)
elephant_relief_height = 0.4
label_size = 3.2
label_depth = 0.6

assert bevel_angle == 45.0, "Geometria wargi zakłada skos 45°"


def slot_points(width):
    """Przekrój rowka (x, y): y = 0 to spód prowadnicy (na dnie kuponu)."""
    half = width / 2
    y_land = floor_thickness + rail_land_height
    y_top = y_land + lip_cover
    above = y_top + lip_top_thickness + 1.0
    return [
        (-half, floor_thickness),
        (half, floor_thickness),
        (half, y_land),
        (half - lip_cover, y_top),
        (half - lip_cover, above),
        (-(half - lip_cover), above),
        (-(half - lip_cover), y_top),
        (-half, y_land),
    ]


def coupon(clearance):
    width = rail_width + clearance
    outer_w = width + 2 * jaw_wall
    outer_h = floor_thickness + rail_land_height + lip_cover + lip_top_thickness
    body = (
        cq.Workplane("XY")
        .center(0, outer_h / 2).rect(outer_w, outer_h)
        .extrude(coupon_length)
    )
    body = body.cut(
        cq.Workplane("XY").polyline(slot_points(width)).close()
        .extrude(coupon_length)
    )
    body = body.cut(
        cq.Workplane("XY").polyline(slot_points(width)).close()
        .offset2D(elephant_relief, "intersection")
        .extrude(elephant_relief_height)
    )
    label = (
        cq.Workplane("XY", origin=(0, floor_thickness / 2,
                                   coupon_length - label_depth))
        .text(f"{width:.1f}", label_size, label_depth,
              halign="center", valign="center")
    )
    return body.cut(label)


outer_h = floor_thickness + rail_land_height + lip_cover + lip_top_thickness
coupons = cq.Workplane("XY")
for i, c in enumerate(clearances):
    coupons = coupons.add(
        coupon(c).translate((0, i * (outer_h + coupon_gap), 0)).vals()
    )

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_dir = Path(__file__).resolve().parents[1] / "stl"
output_dir.mkdir(parents=True, exist_ok=True)
cq.exporters.export(
    cq.Workplane("XY").newObject([cq.Compound.makeCompound(coupons.vals())]),
    str(output_dir / f"tester_arca_{timestamp}.stl"),
)

if "show_object" in globals():
    show_object(coupons, name="Kupony Arca")
