"""Podgląd złożenia napędu przedniego v9 + kontrola kolizji i celowania IR.

Nie eksportuje STL. W CQ-Editorze pokazuje części do druku (kolorowe) oraz
atrapy (półprzezroczyste): prowadnicę, płytkę statywową z zaciskiem głowicy,
nosidło aparatu z czujnikami pilota, czop śruby, sprzęgło, silnik ze śrubami
i nakrętkami uszu, Arduino, ULN2003, płytkę IR ze śrubami i osią świecenia,
przetwornicę z nakrętkami, gniazdo DC i strefę wtyków Dupont.
Uruchomiony z terminala wypisuje:
  - objętości przenikania par brył (powinny być 0), próbę nasuwania
    korpusu z płytką IR od dołu w bazę i dostęp przy montażu płytki IR
    (wkrętak, wsuwanie nakrętek),
  - kąt między osią świecenia diody bocznej D5 a kierunkiem na czujnik
    pilota każdego aparatu (stały — aparat jedzie razem z napędem),
  - wymiary części i najważniejsze luzy.
"""

import importlib
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import naped_model as nm  # noqa: E402
import naped_v9 as v9

importlib.reload(nm)
importlib.reload(v9)

parts = {
    "baza": v9.build_base(),
    "obudowa": v9.build_box(),
    "pokrywa": v9.build_lid(),
}
dummies = {
    "prowadnica": nm.dummy_rail(),
    "plytka_statywowa": nm.dummy_tripod_plate(),
    "zacisk_glowicy": nm.dummy_tripod_clamp(),
    "nosidlo_aparatu": nm.dummy_camera_clamp(),
    "czop_sruby": nm.dummy_screw(),
    "sprzeglo": v9.dummy_coupler(),
    "silnik": v9.dummy_motor(),
    "sruby_silnika": v9.dummy_motor_screws(),
    "sruby_montazowe": v9.dummy_mount_screws(),
    "blokada_arca_m5": v9.dummy_lock_screw(),
    "arduino": v9.dummy_arduino(),
    "uln2003": v9.dummy_uln(),
    "plytka_ir": v9.dummy_ir_pcb(),
    "sruby_ir": v9.dummy_ir_screws(),
    "os_ir": v9.dummy_ir_beam(),
    "przetwornica": v9.place_buck(nm.dummy_buck()),
    "nakretki_przetwornicy": v9.place_buck(nm.dummy_buck_nuts()),
    "gniazdo_dc": v9.dummy_dc_jack(),
    "wtyki_dupont": v9.dummy_dupont(),
    "miejsce_na_wiazke": v9.buck_wire_space(),
}
display_only = {"czujniki_aparatow": nm.dummy_camera_sensors()}
# Atrapy sprawdzane także z innymi atrapami (reszta nachodzi celowo,
# np. sprzęgło na czopie i wałku).
checked_dummies = {"zacisk_glowicy", "sruby_silnika", "sruby_montazowe", "uln2003",
                   "plytka_ir", "sruby_ir", "os_ir", "przetwornica",
                   "nakretki_przetwornicy", "gniazdo_dc", "wtyki_dupont",
                   "miejsce_na_wiazke", "arduino"}
ignored_pairs = {frozenset({"zacisk_glowicy", "plytka_statywowa"})}


def overlap(a, b):
    return sum(s.Volume() for s in a.intersect(b).solids().vals())


def report():
    print("Przenikanie brył [mm³] (oczekiwane 0):")
    names = list(parts) + list(dummies)
    bodies = {**parts, **dummies}
    bad = 0
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if (a in dummies and b in dummies
                    and not {a, b} & checked_dummies):
                continue
            if frozenset({a, b}) in ignored_pairs:
                continue
            v = overlap(bodies[a], bodies[b])
            if v > 0.01 or math.isnan(v):
                bad += 1
                print(f"  !! {a} × {b}: {v:.2f}")
    print("  brak kolizji" if bad == 0 else f"  kolizji: {bad}")

    x, y, z = nm.side_led_point()
    c = (x + v9.ir_dx, y, z)
    n = nm.ir_beam()
    print(f"\nDioda boczna D5: X {c[0]:.1f}  Y {c[1]:.1f}  Z {c[2]:.1f}")
    print(f"Oś świecenia D5: ({n[0]:.2f}, {n[1]:.2f}, {n[2]:.2f}), "
          f"elewacja {nm.ir_beam_elevation:.0f}°")
    print("Aparat  | odległość | elewacja celu | odchyłka od osi D5")
    for name, p in nm.camera_sensors.items():
        d = tuple(pi - ci for pi, ci in zip(p, c))
        length = math.sqrt(sum(v * v for v in d))
        elev = math.degrees(math.asin(d[2] / length))
        dot = sum(a * b for a, b in zip(d, n)) / length
        off = math.degrees(math.acos(max(-1.0, min(1.0, dot))))
        print(f"  {name:6s}| {length:6.0f} mm | {elev:5.1f}°        | {off:5.1f}°")

    ir_x = dummies["plytka_ir"].val().BoundingBox().xmax
    roof = math.degrees(math.atan2(v9.ir_roof_z0 - c[2], c[1] - v9.ir_roof_y0))
    print(f"Obudowa IR (tunel): ściana X {v9.ir_wall_x0:.1f}…{v9.ir_wall_x1:.1f} "
          f"({v9.ir_wall_x0 - ir_x:.1f} mm za płytką), dno Z {v9.ir_floor_z:.1f}, "
          f"dach od Y {v9.ir_roof_y0:.0f}; nad D5 wolne do elewacji {roof:.0f}°")
    ys = ", ".join(f"{y:.1f}" for _, y in v9.ir_base_screws)
    print(f"  śruby M3 tunel ↔ baza: X {v9.ir_screw_x:.1f}, Y {ys}; okienko "
          f"Ø{v9.ir_window_d[0]:.0f}→{v9.ir_window_d[1]:.0f}, otwory na wkrętak "
          f"Ø{v9.ir_driver_hole:.0f}; wycięcie płyty nad D5 X {v9.xr:.1f}…"
          f"{v9.ir_notch_x1:.1f}")
    print(f"  połączenie tunelu z korpusem: klin {v9.ir_root_gusset:.1f} × "
          f"{v9.ir_root_gusset:.1f} mm pod dnem, wysokość styku "
          f"{v9.wall + v9.ir_root_gusset:.1f} mm zamiast {v9.wall:.1f} mm")

    # Korpus z płytką IR wsuwany od dołu w bazę: baza nad położeniem
    # końcowym nie może zahaczyć o korpus ani o płytkę.
    on_box = parts["obudowa"].union(dummies["plytka_ir"]).union(dummies["sruby_ir"])
    hits = [s for s in (0.5, 2.0, 6.0, 15.0, 30.0)
            if overlap(parts["baza"].translate((0, 0, s)), on_box) > 0.01]
    print("Nasuwanie korpusu od dołu: " + ("bez zaczepień" if not hits
                                           else f"!! zaczepia przy {hits} mm"))
    bad += len(hits)

    # Montaż płytki IR: wkrętak przez otwory w ścianie tunelu do łbów M2,5,
    # nakrętki M2,5 wsuwane od środka korpusu, M3 tunelu od środka tunelu.
    access = []
    for px, py in nm.pcb_holes:
        _, y, z = nm.pcb_point(px, py, 0)
        access.append(("wkrętak M2,5", parts["obudowa"].union(parts["baza"]),
                       nm.cyl_x(y, z, v9.ir_front_x + 2.0, v9.ir_wall_x1 + 15, 5.0)))
        access.append(("nakrętka M2,5", parts["obudowa"], v9.hex_x(y, z, 20, v9.right, 5.0)))
    f = v9.nut_pocket_flats / 2 - 0.1
    for x, y in v9.ir_base_screws:
        access.append(("nakrętka M3 tunelu", parts["obudowa"].union(dummies["plytka_ir"]),
                       nm.block(v9.ir_front_x, x, y - f, y + f,
                                -v9.nut_skin - v9.nut_height - 0.1, -v9.nut_skin - 0.1)))
    blocked = [n for n, body, path in access if overlap(body, path) > 0.01]
    print("Dostęp (wkrętak, wsuwanie nakrętek IR): " + (
        "wolny" if not blocked else f"!! zablokowany: {blocked}"))
    bad += len(blocked)

    for name, body in parts.items():
        bb = body.val().BoundingBox()
        if len(body.solids().vals()) != 1 or not body.val().isValid():
            raise ValueError(f"{name}: część nie jest pojedynczą poprawną bryłą")
        print(f"\n{name}: {bb.xlen:.1f} × {bb.ylen:.1f} × {bb.zlen:.1f} mm "
              f"(X {bb.xmin:.1f}…{bb.xmax:.1f}, Y {bb.ymin:.1f}…{bb.ymax:.1f}, "
              f"Z {bb.zmin:.1f}…{bb.zmax:.1f}), "
              f"bryły: {len(body.solids().vals())}, "
              f"poprawna: {body.val().isValid()}")

    coupler_bottom = nm.screw_axis_z - nm.coupler_diameter / 2
    clamp_top = -nm.rail_height - nm.tripod_clamp_drop
    print(f"\nWysięg przed czoło prowadnicy: {v9.front:.1f} mm")
    print(f"Wysokość zespołu (góra płyty → dno obudowy): "
          f"{nm.base_plate - v9.bottom:.1f} mm")
    print(f"Pas przy listwie cyfrowej: {v9.right - v9.front_board_r:.1f} mm; "
          f"strefa wiązki przetwornicy: {v9.buck_l - v9.left:.1f} mm")
    print(f"Luz sprzęgło ↔ zacisk głowicy (Z): "
          f"{coupler_bottom - clamp_top:.1f} mm — ZMIERZ zacisk")
    print(f"Silnik: płaszczyzna uszu Y {v9.motor_face_y:.1f}, sprzęgło Y "
          f"{v9.coupler_y0:.1f}…{v9.coupler_y1:.1f}; w sprzęgle wałek silnika "
          f"{v9.coupler_y1 - v9.shaft_tip_y:.1f} mm, czop śruby "
          f"{nm.screw_stub - v9.coupler_y0:.1f} mm, odstęp końców "
          f"{v9.shaft_tip_y - nm.screw_stub:.1f} mm")
    if bad:
        raise ValueError(f"Złożenie v9: kolizje ({bad})")


if __name__ == "__main__":
    report()

if "show_object" in globals():
    colors = {"baza": (70, 130, 200), "obudowa": (90, 170, 90), "pokrywa": (240, 160, 45)}
    for name, body in parts.items():
        show_object(body, name=name, options={"color": colors[name]})
    for name, body in {**dummies, **display_only}.items():
        show_object(body, name=name,
                    options={"color": (160, 160, 160), "alpha": 0.6})
