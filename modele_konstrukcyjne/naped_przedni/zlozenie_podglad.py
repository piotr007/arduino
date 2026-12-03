"""Podgląd złożenia napędu przedniego v8 + kontrola kolizji i celowania IR.

Nie eksportuje STL. W CQ-Editorze pokazuje części do druku (kolorowe) oraz
atrapy (półprzezroczyste): prowadnicę, płytkę statywową z zaciskiem głowicy,
nosidło aparatu z czujnikami pilota, czop śruby, sprzęgło, silnik z
nakrętkami uszu, Arduino, ULN2003, płytkę IR ze śrubami i osią świecenia,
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

importlib.reload(nm)

parts = {
    "baza": nm.build_base(),
    "obudowa": nm.build_box(),
}
dummies = {
    "prowadnica": nm.dummy_rail(),
    "plytka_statywowa": nm.dummy_tripod_plate(),
    "zacisk_glowicy": nm.dummy_tripod_clamp(),
    "nosidlo_aparatu": nm.dummy_camera_clamp(),
    "czop_sruby": nm.dummy_screw(),
    "sprzeglo": nm.dummy_coupler(),
    "silnik": nm.dummy_motor(),
    "nakretki_silnika": nm.dummy_motor_nuts(),
    "arduino": nm.dummy_arduino(),
    "uln2003": nm.dummy_uln(),
    "plytka_ir": nm.dummy_ir_pcb(),
    "sruby_ir": nm.dummy_ir_screws(),
    "os_ir": nm.dummy_ir_beam(),
    "przetwornica": nm.dummy_buck(),
    "nakretki_przetwornicy": nm.dummy_buck_nuts(),
    "gniazdo_dc": nm.dummy_dc_jack(),
    "wtyki_dupont": nm.dummy_dupont(),
}
display_only = {"czujniki_aparatow": nm.dummy_camera_sensors()}
# Atrapy sprawdzane także z innymi atrapami (reszta nachodzi celowo,
# np. sprzęgło na czopie i wałku).
checked_dummies = {"zacisk_glowicy", "nakretki_silnika", "uln2003",
                   "plytka_ir", "sruby_ir", "os_ir", "przetwornica",
                   "nakretki_przetwornicy", "gniazdo_dc", "wtyki_dupont"}
ignored_pairs = {frozenset({"zacisk_glowicy", "plytka_statywowa"})}


def overlap(a, b):
    try:
        return sum(s.Volume() for s in a.intersect(b).vals())
    except Exception:
        return float("nan")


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

    c = nm.side_led_point()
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
        print(f"\n{name}: {bb.xlen:.1f} × {bb.ylen:.1f} × {bb.zlen:.1f} mm "
              f"(X {bb.xmin:.1f}…{bb.xmax:.1f}, Y {bb.ymin:.1f}…{bb.ymax:.1f}, "
              f"Z {bb.zmin:.1f}…{bb.zmax:.1f}), "
              f"bryły: {len(body.solids().vals())}, "
              f"poprawna: {body.val().isValid()}")

    coupler_bottom = nm.screw_axis_z - nm.coupler_diameter / 2
    clamp_top = -nm.rail_height - nm.tripod_clamp_drop
    print(f"\nWysięg przed czoło prowadnicy: {nm.y_front:.1f} mm")
    print(f"Wysokość zespołu (góra płyty → dno obudowy): "
          f"{nm.base_plate - nm.box_bottom:.1f} mm")
    print(f"Luz sprzęgło ↔ zacisk głowicy (Z): "
          f"{coupler_bottom - clamp_top:.1f} mm — ZMIERZ zacisk")


if __name__ == "__main__":
    report()

if "show_object" in globals():
    colors = {"baza": (70, 130, 200), "obudowa": (90, 170, 90)}
    for name, body in parts.items():
        show_object(body, name=name, options={"color": colors[name]})
    for name, body in {**dummies, **display_only}.items():
        show_object(body, name=name,
                    options={"color": (160, 160, 160), "alpha": 0.6})
