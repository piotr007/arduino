"""Podgląd złożenia napędu przedniego + kontrola kolizji i celowania IR.

Nie eksportuje STL. W CQ-Editorze pokazuje części do druku (kolorowe) oraz
atrapy: prowadnicę, czop śruby, sprzęgło, silnik, Arduino, ULN2003, płytkę
IR, przetwornicę SBC-Buck02 z nakrętkami, gniazdo DC i strefę wtyków Dupont
(półprzezroczyste). Uruchomiony z terminala wypisuje:
  - objętości przenikania par brył (powinny być 0),
  - kąt między osią świecenia diody bocznej D5 a kierunkiem na czujnik
    pilota w aparacie dla kilku położeń wózka.
"""

import importlib
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import naped_model as nm  # noqa: E402

importlib.reload(nm)

# --- Szacunek położenia czujnika pilota a6000 (ZMIERZ na zestawie) ---------
cam_sensor_x = 45.0               # w prawo od osi prowadnicy (grip)
cam_sensor_z = 100.0              # nad spodem prowadnicy
cam_front_positions = [0.0, -40.0, -80.0, -120.0, -155.0]   # Y przodu aparatu

parts = {
    "baza": nm.build_base(),
    "obudowa": nm.build_box(),
    "uchwyt_ir": nm.build_ir_holder(),
}
dummies = {
    "prowadnica": nm.dummy_rail(),
    "czop_sruby": nm.dummy_screw(),
    "sprzeglo": nm.dummy_coupler(),
    "silnik": nm.dummy_motor(),
    "arduino": nm.dummy_arduino(),
    "uln2003": nm.dummy_uln(),
    "plytka_ir": nm.dummy_ir_pcb(),
    "przetwornica": nm.dummy_buck(),
    "nakretki_przetwornicy": nm.dummy_buck_nuts(),
    "gniazdo_dc": nm.dummy_dc_jack(),
    "wtyki_dupont": nm.dummy_dupont(),
}
# Atrapy sprawdzane także z innymi atrapami (reszta nachodzi celowo,
# np. sprzęgło na czopie i wałku).
checked_dummies = {"przetwornica", "nakretki_przetwornicy", "gniazdo_dc",
                   "wtyki_dupont"}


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
            v = overlap(bodies[a], bodies[b])
            if v > 0.01 or math.isnan(v):
                bad += 1
                print(f"  !! {a} × {b}: {v:.2f}")
    print("  brak kolizji" if bad == 0 else f"  kolizji: {bad}")

    c = nm.side_led_point()
    n = nm.ir_beam()
    print(f"\nDioda boczna D5: X {c[0]:.1f}  Y {c[1]:.1f}  Z {c[2]:.1f}")
    print(f"Oś świecenia D5: ({n[0]:.2f}, {n[1]:.2f}, {n[2]:.2f})")
    print("Przód aparatu Y | elewacja celu | odchyłka od osi D5")
    for y in cam_front_positions:
        d = (cam_sensor_x - c[0], y - c[1], cam_sensor_z - c[2])
        length = math.sqrt(sum(v * v for v in d))
        elev = math.degrees(math.asin(d[2] / length))
        dot = sum(a * b for a, b in zip(d, n)) / length
        off = math.degrees(math.acos(max(-1.0, min(1.0, dot))))
        print(f"  {y:7.0f}       | {elev:5.1f}°        | {off:5.1f}°")

    for name, body in parts.items():
        bb = body.val().BoundingBox()
        print(f"\n{name}: {bb.xlen:.1f} × {bb.ylen:.1f} × {bb.zlen:.1f} mm, "
              f"bryły: {len(body.solids().vals())}, "
              f"poprawna: {body.val().isValid()}")


if __name__ == "__main__":
    report()

if "show_object" in globals():
    colors = {"baza": (70, 130, 200), "obudowa": (90, 170, 90),
              "uchwyt_ir": (230, 140, 40)}
    for name, body in parts.items():
        show_object(body, name=name, options={"color": colors[name]})
    for name, body in dummies.items():
        show_object(body, name=name,
                    options={"color": (160, 160, 160), "alpha": 0.6})
