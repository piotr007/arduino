"""Podgląd złożenia napędu przedniego v9 + kontrola kolizji i celowania IR.

Nie eksportuje STL. W CQ-Editorze pokazuje części do druku (kolorowe) oraz
atrapy (półprzezroczyste): prowadnicę, płytkę statywową z zaciskiem głowicy,
nosidło aparatu z czujnikami pilota, czop śruby, sprzęgło, silnik ze śrubami
i nakrętkami uszu, Arduino, ULN2003, płytkę IR ze śrubami i osią świecenia,
przetwornicę z nakrętkami, gniazdo DC i strefę wtyków Dupont.
Uruchomiony z terminala wypisuje:
  - objętości przenikania par brył (powinny być 0),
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
    "plytka_ir": nm.dummy_ir_pcb().translate((v9.ir_dx, 0, 0)),
    "sruby_ir": nm.dummy_ir_screws().translate((v9.ir_dx, 0, 0)),
    "os_ir": nm.dummy_ir_beam().translate((v9.ir_dx, 0, 0)),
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
