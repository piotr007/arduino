"""Szkic poglądowy wariantu 4b („L” z prostymi wtykami Dupont) napędu na W-200 (nie CAD).

Wariant 4, ale bez wtyków kątowych 90° — użytkownik ma już proste przewody
do IR i do ULN2003. Proste wtyki Arduino sięgają 26,5 mm nad płytkę, więc
zamiast pogłębiać obudowę (wysięg ok. 77) poszerzam ją o 8 mm w lewo:
Arduino dosunięte do prawej ściany, ULN2003 i przetwornica przesunięte w lewo,
a wtyki listwy cyfrowej przechodzą obok nich wolnym pasem przy prawej ścianie.
Opisy na rysunku są po angielsku (prośba użytkownika).
Wymiary wspólne z modelem biorę z `naped_model.py`.

Układ jak w modelu: Y wzdłuż prowadnicy (Y = 0 czoło, obiektyw patrzy w +Y),
X + w prawo zza aparatu, Z = 0 górna płaszczyzna jaskółki.

Uruchom z `modele_konstrukcyjne/`:
    ../../../cadquery_models/.venv/bin/python naped_przedni/szkice/szkic_wariantu4b.py
"""
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.patches import Circle, Polygon, Rectangle

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT.parent))
sys.dont_write_bytecode = True
import naped_model as m  # noqa: E402

C_RAIL = "#9e9e9e"
C_CAM = "#d0d0d0"
C_BASE = "#f39c12"
C_BOX = "#4fa3d9"
C_LID = "#1f6fa8"
C_MOTOR = "#2e7d32"
C_COUP = "#c9a227"
C_TRIPOD = "#8d6e63"
C_IR = "#d62728"
C_ARD = "#1565c0"
C_ULN = "#7b1fa2"
C_BUCK = "#ad1457"
C_V8 = "#7f8c8d"

# --- prowadnica, zacisk Arca, silnik (z modelu v8, bez zmian) ------------------
RAIL_Y = (-200.0, 0.0)
RAIL_HALF = m.rail_width / 2
RAIL_H = m.rail_height
DOVE = m.rail_dovetail_height
AXIS_Z = m.screw_axis_z
PLATE_T = m.base_plate
CLAMP_Y = (-m.clamp_length, 0.0)
JAW_R = m.neck_half
JAW_L = m.jaw_left_x
WALL_Y = (m.wall_y0, m.wall_y1)
WALL_HALF = m.motor_wall_half
WALL_BOTTOM = m.motor_wall_bottom
MOTOR_Y = (m.wall_y1, m.motor_body_y1)
MOTOR_ZC = m.motor_body_z
MOTOR_R = m.motor_body_diameter / 2
EAR_X = m.motor_ear_spacing / 2
WIREBOX_HALF = m.motor_wirebox_width / 2
WIREBOX_Z = MOTOR_ZC - m.motor_wirebox_reach      # dół puszki przewodu, Z −34,5
WIREBOX_Y = (36.0, 47.0)
GUSSET_END = m.wall_y1 + m.gusset_length
COUP_Y = (m.coupler_space - 0.5 - m.coupler_length, m.coupler_space - 0.5)
COUP_R = m.coupler_diameter / 2
SHAFT_TIP = m.wall_y1 - m.motor_shaft_length      # koniec wałka silnika, Y 22

# --- statyw (nieruchomy; prowadnica jedzie nad nim) ---------------------------
TRIPOD_FRONT = (m.tripod_front_y - m.tripod_plate, m.tripod_front_y)
TRIPOD_REAR = (RAIL_Y[0] + 3.5, RAIL_Y[0] + 3.5 + m.tripod_plate)
HEAD_TOP = -RAIL_H - m.tripod_clamp_drop
HEAD_Y = (TRIPOD_FRONT[0] - m.tripod_clamp_overhang,
          TRIPOD_FRONT[1] + m.tripod_clamp_overhang)
HEAD_HALF = m.tripod_clamp_width / 2
HEAD_BOT = HEAD_TOP - m.tripod_clamp_height

# --- aparat (a6000; oś obiektywu — szacunek, ZMIERZ) ---------------------------
CAM_BASE = m.camera_clamp_height                  # 23, zmierzone 2026-12-03
CAM_CLAMP_Y = m.camera_clamp_y
CAM_CLAMP_HALF = m.camera_clamp_width / 2
CAM_FRONT = -155.0
CAM_TOP = CAM_BASE + 67.0
CAM_HALF = 60.0
LENS_AXIS = CAM_BASE + 33.0
LENSES = (                                        # opis, średnica, długość, styl
    ("Ø62 (E 30 mm macro)", 62.0, 60.0, ":"),
    ("Ø79 (FE 90 mm macro)", 79.0, 130.0, "--"),
)
SENSORS = m.camera_sensors
PUPIL_Y = CAM_FRONT + 45.0                        # źrenica ob. 30 mm (≈)
HALF_V = math.degrees(math.atan(15.6 / 2 / 30.0))  # APS-C, 30 mm, pion

# --- wariant 4b: pionowa obudowa pod silnikiem, proste wtyki Dupont ------------
WALL = m.wall
XR_IN = 33.5                    # prawa ściana jak w wariancie 4 (IR bez zmian)
XR_OUT = XR_IN + WALL
V4_HALF_OUT = 33.5 + WALL       # wariant 4 (dla porównania)
REAR_Y = 10.0                   # tylna ściana dolnej części (przed zaciskiem głowicy)
REAR_IN = REAR_Y + WALL
SIDE_Y0 = m.inner_rear          # górna część ścian bocznych od Y 24 (śruby sprzęgła z boku)
CEIL_TOP = -26.0                # strop tylnej części: pod sprzęgłem i ścianą silnika
CEIL_IN = CEIL_TOP - WALL
FLOOR_IN = -108.0
BOX_BOT = FLOOR_IN - WALL

# Warstwa 1: Arduino na tylnej ścianie, elementami do przodu, USB-C w dół,
# dosunięte do prawej ściany (listwa cyfrowa przy prawej ścianie).
# Płytka: x (długość, 0 przy USB-C) → Z w górę, y (0 przy listwie zasilania) → X.
ARD_POST = 3.0
ARD_PCB_Y = (REAR_IN + ARD_POST, REAR_IN + ARD_POST + m.arduino_thickness)
ARD_STRAIGHT_Y = ARD_PCB_Y[1] + m.dupont_top + m.dupont_bend   # proste wtyki + zagięcie
ARD_PARTS_Y = ARD_PCB_Y[1] + m.arduino_header_height           # listwy żeńskie, ICSP
ARD_JACK_Y = ARD_PCB_Y[1] + 11.0
ARD_X = (XR_IN - 1.0 - m.arduino_width, XR_IN - 1.0)
ARD_Z0 = FLOOR_IN + 3.0                           # krawędź z USB-C i gniazdem DC
ARD_Z1 = ARD_Z0 + m.arduino_length
DIG_X = ARD_X[0] + 50.8                           # listwa cyfrowa
PWR_X = ARD_X[0] + 2.54                           # listwa zasilania
DIG_Z = (ARD_Z0 + m.dupont_right_x[0], ARD_Z0 + m.dupont_right_x[1])
PWR_Z = (ARD_Z0 + m.dupont_left_x[0], ARD_Z0 + m.dupont_left_x[1])
PLUG = 1.27                                       # pół obudowy wtyku 2,54
# Zajęte piny (środki, x płytki): D11…D8 33,80…41,42 i D3 56,13; 5V, GND, GND, VIN 37,85…45,47
DIG_USED = (ARD_Z0 + 33.80 - PLUG, ARD_Z0 + 56.13 + PLUG)
PWR_USED = (ARD_Z0 + 37.85 - PLUG, ARD_Z0 + 45.47 + PLUG)
USB_X = ARD_X[0] + m.usb_c_center_y
JACK_X = ARD_X[0] + m.jack_center_y
ARD_HOLES = [(ARD_X[0] + y, ARD_Z0 + x) for x, y in m.arduino_holes]

# Warstwa 2: ULN2003 i przetwornica na przedniej pokrywie, elementami do tyłu,
# przesunięte w lewo: naprzeciw listwy cyfrowej Arduino zostaje wolny pas.
DIG_GAP = 2.0                                     # wtyki listwy cyfrowej ↔ płytki przednie
FRONT_X1 = DIG_X - PLUG - DIG_GAP                 # prawa krawędź płytek przednich
FACE_Y = 35.0                                     # czoło przetwornicy jak w wariancie 4
F_PCB = (FACE_Y + m.buck_parts, FACE_Y + m.buck_parts + m.buck_pcb)
LID_IN = F_PCB[1] + m.buck_post_height
LID_OUT = LID_IN + WALL
ULN_FACE = F_PCB[0] - m.uln_parts                 # proste wtyki IN1–IN4 i silnika
CABLE_GAP = 5.5                                   # pod puszką przewodu silnika
ULN_Z = (WIREBOX_Z - CABLE_GAP - m.uln_width, WIREBOX_Z - CABLE_GAP)
ULN_X = (FRONT_X1 - m.uln_length, FRONT_X1)
BUCK_Z = (ULN_Z[0] - 3.0 - m.buck_width, ULN_Z[0] - 3.0)
BUCK_X = (FRONT_X1 - m.buck_length, FRONT_X1)     # zacisk po lewej (X−)
TERM_X = (BUCK_X[0] + m.buck_terminal[0], BUCK_X[0] + m.buck_terminal[1])
TERM_Z = (BUCK_Z[1] - m.buck_terminal[3], BUCK_Z[1] - m.buck_terminal[2])
TERM_Y = (F_PCB[0] - m.buck_terminal_height, F_PCB[0])
XL_IN = -41.5                                     # lewa ściana odsunięta o 8 mm
XL_OUT = XL_IN - WALL
WIRE_ZONE_X = (XL_IN, BUCK_X[0])
DC_Y, DC_Z = 44.0, -50.0                          # gniazdo DC w lewej ścianie
DC_BODY = m.dc_panel_depth
# Alternatywa bez poszerzania: warstwy naprzeciw siebie, pokrywa dalej do przodu.
ALT_LID_OUT = ARD_STRAIGHT_Y + 6.0 + m.uln_parts + m.buck_pcb + m.buck_post_height + WALL

# IR jak w v8: płytka na zewnątrz prawej ściany, pochylona 27°, D5 z tyłu u góry.
IR_TILT = m.ir_beam_elevation
IR_BACK_X = XR_OUT + m.ir_standoff
D5 = (IR_BACK_X + 2.1, 29.3, -8.1)
_ct, _st = math.cos(math.radians(IR_TILT)), math.sin(math.radians(IR_TILT))
_o = (m.ir_origin_y, m.ir_origin_z)               # narożnik przy JST, górna krawędź
IR_POLY = [(_o[0] + a * -_ct * m.pcb_length + b * -_st * m.pcb_width,
            _o[1] + a * _st * m.pcb_length + b * -_ct * m.pcb_width)
           for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
IR_ZS = (min(p[1] for p in IR_POLY), max(p[1] for p in IR_POLY))
IR_YS = (min(p[0] for p in IR_POLY), max(p[0] for p in IR_POLY))


def ir_elevation(sensor):
    sx, sy, sz = sensor
    return math.degrees(math.atan2(sz - D5[2], math.hypot(sx - D5[0], sy - D5[1])))


def ir_azimuth(sensor):
    sx, sy, _ = sensor
    return math.degrees(math.atan2(sx - D5[0], D5[1] - sy))


IR_EL = {k: ir_elevation(v) for k, v in SENSORS.items()}


def fov_low(y):
    """Dolna krawędź kadru (ob. 30 mm, ostrość daleko) na odległości y."""
    return LENS_AXIS - (y - PUPIL_Y) * math.tan(math.radians(HALF_V))


# Kontrola luzów szkicu (nie zastępuje CAD)
assert ARD_Z1 < CEIL_IN - 2, "Arduino pod stropem tylnej części"
assert CEIL_TOP < WALL_BOTTOM and CEIL_TOP < AXIS_Z - COUP_R, "strop pod sprzęgłem i ścianą"
assert ARD_X[0] > XL_IN + DC_BODY, "Arduino obok korpusu gniazda DC"
assert ARD_STRAIGHT_Y < LID_IN - 5, "proste wtyki Arduino + zagięcie przed pokrywą"
assert ULN_FACE >= ARD_PARTS_Y + 3, "wtyki ULN ↔ listwy i ICSP Arduino"
assert FACE_Y >= ARD_JACK_Y + 3, "przetwornica ↔ gniazdo DC Arduino"
assert max(ULN_X[1], BUCK_X[1]) + DIG_GAP <= DIG_X - PLUG, "pas wtyków listwy cyfrowej wolny"
assert PWR_X + PLUG + 2 <= ULN_X[0], "wtyki zasilania obok ULN"
assert PWR_USED[0] > BUCK_Z[1] + 2, "wtyki zasilania nad przetwornicą"
assert ULN_Z[1] < WIREBOX_Z, "ULN pod puszką przewodu silnika"
assert BUCK_Z[0] > FLOOR_IN and ARD_Z0 - 1.5 > FLOOR_IN, "płytki nad dnem"
assert LID_IN > MOTOR_Y[1] + 3, "pokrywa przed silnikiem"
assert REAR_Y - HEAD_Y[1] >= 5, "tylna ściana przed zaciskiem głowicy"
assert DC_Z - 5.5 > BUCK_Z[1] and XL_IN + DC_BODY < ULN_X[0], "gniazdo DC wolne"
assert (XL_IN + DC_BODY + 2 <= PWR_X - PLUG
        or DC_Z - 5.5 > PWR_USED[1] + 2), "gniazdo DC ↔ wtyki zasilania"
assert IR_YS[0] > SIDE_Y0, "płytka IR na górnej części prawej ściany"
assert WIRE_ZONE_X[1] - WIRE_ZONE_X[0] >= 22, "strefa przewodów przy zacisku"


# --- pomocnicze ---------------------------------------------------------------
def rect(ax, x0, x1, y0, y1, **kw):
    kw.setdefault("lw", 1.2)
    ax.add_patch(Rectangle((min(x0, x1), min(y0, y1)), abs(x1 - x0), abs(y1 - y0), **kw))


def dim(ax, p1, p2, text, off=(0, 0), color="k", fs=8):
    ax.annotate("", xy=p1, xytext=p2,
                arrowprops=dict(arrowstyle="<->", color=color, lw=0.9))
    mx, my = (p1[0] + p2[0]) / 2 + off[0], (p1[1] + p2[1]) / 2 + off[1]
    ax.text(mx, my, text, ha="center", va="center", fontsize=fs, color=color,
            bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.85))


def label(ax, xy, txt, xytext, fs=7.5, color="k", ha="left"):
    ax.annotate(txt, xy=xy, xytext=xytext, fontsize=fs, color=color, ha=ha,
                arrowprops=dict(arrowstyle="-", color=color, lw=0.6),
                bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.85))


def beam(ax, p0, p1):
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle="->", color=C_IR, lw=1.1, ls="--"))


def note(ax, x, y, txt, fs=7, color="k", ha="center", va="center"):
    ax.text(x, y, txt, fontsize=fs, color=color, ha=ha, va=va,
            bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.85))


# --- widok z boku (Y–Z), od strony +X ------------------------------------------
def side(ax):
    t = math.tan(math.radians(HALF_V))
    y_lf, y_end = CAM_FRONT + LENSES[0][2], 195.0
    ax.add_patch(Polygon([(y_lf, fov_low(y_lf) + 2 * (y_lf - PUPIL_Y) * t),
                          (y_end, fov_low(y_end) + 2 * (y_end - PUPIL_Y) * t),
                          (y_end, fov_low(y_end)), (y_lf, fov_low(y_lf))],
                         closed=True, fc="#fff59d", ec="#fbc02d", lw=0.6, alpha=0.35,
                         zorder=0))
    ax.plot([y_lf, y_end], [LENS_AXIS] * 2, ls="-.", color="#a07800", lw=0.7)
    note(ax, 150, 96, "example vertical field of view\n30 mm lens on APS-C, focus far",
         color="#a07800")
    label(ax, (LID_OUT, fov_low(LID_OUT)),
          f"lower frame edge ≈ +{fov_low(LID_OUT):.0f} at Y {LID_OUT:.0f}",
          (78, 40), color="#a07800")
    label(ax, (m.y_front, PLATE_T), "v8 / variant 1 front corner\nreaches into the frame",
          (125, 22), color=C_V8)

    # prowadnica
    rect(ax, *RAIL_Y, -DOVE, 0, fc="#bdbdbd", ec="k")
    rect(ax, *RAIL_Y, -RAIL_H, -DOVE, fc=C_RAIL, ec="k")
    rect(ax, -232, -200, AXIS_Z - 11, AXIS_Z + 11, fc="#757575", ec="k")
    ax.plot([-232, MOTOR_Y[1]], [AXIS_Z] * 2, ls="--", color="k", lw=0.6)
    note(ax, -172, -9.5, "W-200 rail", fs=6.5)

    # statyw (nieruchomy) — skrajne przednie położenie stopki
    rect(ax, *TRIPOD_FRONT, -RAIL_H - 10, -RAIL_H, fc=C_TRIPOD, ec="k", alpha=0.8)
    rect(ax, *TRIPOD_REAR, -RAIL_H - 10, -RAIL_H, fc="none", ec=C_TRIPOD, ls=":")
    rect(ax, *HEAD_Y, HEAD_BOT, HEAD_TOP, fc="none", ec=C_TRIPOD, ls="--")
    rect(ax, -32, -12, -120, HEAD_BOT, fc="none", ec=C_TRIPOD, ls="--")
    note(ax, -22, -95, "tripod head\n(stationary)", color=C_TRIPOD)
    ax.annotate("", xy=(TRIPOD_REAR[0] + 19, -30), xytext=(TRIPOD_FRONT[0] + 19, -30),
                arrowprops=dict(arrowstyle="<->", color=C_TRIPOD, lw=0.8))
    note(ax, -110, -30, "tripod foot travel relative to the rail", color=C_TRIPOD)
    label(ax, (HEAD_Y[0], HEAD_TOP), f"head clamp top ≈ −{-HEAD_TOP:.0f}, front end of\n"
          "travel shown (MEASURE head + knobs)", (-185, -62), color=C_TRIPOD)

    # aparat i obiektywy
    rect(ax, *CAM_CLAMP_Y, 0, CAM_BASE, fc="#9e9e9e", ec="k")
    rect(ax, CAM_CLAMP_Y[0], CAM_FRONT, CAM_BASE, CAM_TOP, fc=C_CAM, ec="k")
    note(ax, -177, 72, "a6000", fs=8)
    note(ax, -175, 11, "camera clamp", fs=6.5)
    for _, d, length, ls in LENSES:
        fc = "#e0e0e0" if ls == ":" else "none"
        rect(ax, CAM_FRONT, CAM_FRONT + length, LENS_AXIS - d / 2, LENS_AXIS + d / 2,
             fc=fc, ec="#555", ls=ls, lw=1.0)
    note(ax, -125, LENS_AXIS + 4, "lens Ø62", fs=7)
    label(ax, (-45, LENS_AXIS + 39.5), "lens Ø79 × 130", (-80, 101))
    for (sx, sy, sz), mk in zip(SENSORS.values(), ("o", "s")):
        ax.plot(sy, sz, mk, color=C_IR, ms=5, zorder=5)
    label(ax, (SENSORS["a6000"][1], SENSORS["a6000"][2]), "IR sensor a6000 (≈)",
          (-232, 95), color=C_IR)
    label(ax, (SENSORS["a7 II"][1], SENSORS["a7 II"][2]), "a7 II (≈)",
          (-232, 103), color=C_IR)

    # porównanie: v8 i alternatywa „głębiej zamiast szerzej”
    rect(ax, m.y_rear, m.y_front, m.box_bottom, PLATE_T, fc="none", ec=C_V8, ls="--",
         lw=1.0)
    note(ax, 112, -40, "v8 box ≈ variant 1\n(dashed, for comparison)", color=C_V8)
    rect(ax, LID_OUT, ALT_LID_OUT, BOX_BOT, PLATE_T, fc="none", ec=C_LID, ls=":", lw=1.0)
    label(ax, (ALT_LID_OUT, -80), f"alternative without widening:\nlayers face to face, "
          f"overhang ≈{ALT_LID_OUT:.0f}", (100, -78), fs=6.5, color=C_LID)

    # moduł Arca + ściana silnika (sprawdzony; płyta tylko skrócona)
    rect(ax, CLAMP_Y[0], LID_OUT, 0, PLATE_T, fc=C_BASE, ec="k")
    rect(ax, *CLAMP_Y, -m.jaw_depth, 0, fc=C_BASE, ec="k", alpha=0.35, ls="--")
    rect(ax, 0, m.end_stop_length, -m.end_stop_depth, 0, fc=C_BASE, ec="k")
    rect(ax, *WALL_Y, WALL_BOTTOM, PLATE_T, fc=C_BASE, ec="k")
    ax.add_patch(Polygon([(WALL_Y[1], 0), (GUSSET_END, 0),
                          (WALL_Y[1], -m.gusset_depth)], closed=True, fc=C_BASE,
                         ec="k", alpha=0.6))
    rect(ax, *COUP_Y, AXIS_Z - COUP_R, AXIS_Z + COUP_R, fc=C_COUP, ec="k", alpha=0.9)
    rect(ax, *MOTOR_Y, MOTOR_ZC - MOTOR_R, MOTOR_ZC + MOTOR_R, fc=C_MOTOR, ec="k",
         alpha=0.85)
    rect(ax, *WIREBOX_Y, WIREBOX_Z, MOTOR_ZC - MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.6)
    label(ax, (-30, PLATE_T), "horizontal leg: proven Arca clamp + motor wall\n"
          "(v8, unchanged; plate shortened 110 → 58.5)", (-118, 40), color="#b9770e")
    label(ax, (14, AXIS_Z - COUP_R), "coupler: set screws reachable\nfrom the side (Y 0…24)",
          (-75, -50), fs=7)

    # pionowa obudowa (L) — w tym widoku taka sama jak w wariancie 4
    ax.add_patch(Polygon([(SIDE_Y0, 0), (LID_OUT, 0), (LID_OUT, BOX_BOT),
                          (REAR_Y, BOX_BOT), (REAR_Y, CEIL_TOP), (SIDE_Y0, CEIL_TOP)],
                         closed=True, fc=C_BOX, ec="k", alpha=0.15, lw=1.6))
    rect(ax, REAR_Y, REAR_IN, BOX_BOT, CEIL_TOP, fc=C_BOX, ec="k", alpha=0.6)
    rect(ax, REAR_Y, SIDE_Y0, CEIL_IN, CEIL_TOP, fc=C_BOX, ec="k", alpha=0.6)
    rect(ax, REAR_Y, LID_IN, BOX_BOT, FLOOR_IN, fc=C_BOX, ec="k", alpha=0.6)
    rect(ax, LID_IN, LID_OUT, BOX_BOT, 0, fc=C_LID, ec="k", alpha=0.7, hatch="///")

    # warstwa 1: Arduino (krawędzią) z prostymi wtykami
    rect(ax, REAR_IN, ARD_PCB_Y[0], ARD_Z0 + 10, ARD_Z0 + 16, fc=C_BOX, ec="k")
    rect(ax, REAR_IN, ARD_PCB_Y[0], ARD_Z1 - 16, ARD_Z1 - 10, fc=C_BOX, ec="k")
    rect(ax, *ARD_PCB_Y, ARD_Z0, ARD_Z1, fc=C_ARD, ec="k")
    rect(ax, ARD_PCB_Y[1], ARD_PARTS_Y, *DIG_Z, fc="#333", ec="k", alpha=0.5)
    rect(ax, ARD_PCB_Y[1], ARD_PCB_Y[1] + m.dupont_top, *DIG_USED, fc=C_ARD, ec="k",
         alpha=0.35, hatch="xx", zorder=2)
    rect(ax, ARD_PCB_Y[1] + m.dupont_top, ARD_STRAIGHT_Y, *DIG_USED, fc="none", ec=C_ARD,
         ls="--", lw=0.9, zorder=2)
    rect(ax, ARD_PCB_Y[1], ARD_PCB_Y[1] + 3.3, ARD_Z0 - 1.5, ARD_Z0 + 7, fc="#555",
         ec="k", lw=0.8)
    rect(ax, 13.0, 25.0, BOX_BOT - 0.01, FLOOR_IN + 0.01, fc="w", ec="k", lw=0.6)
    ax.annotate("", xy=(19, BOX_BOT - 9), xytext=(19, ARD_Z0 - 1.5),
                arrowprops=dict(arrowstyle="->", color="k", lw=0.9))
    note(ax, sum(ARD_PCB_Y) / 2 + 4, -88, "Arduino", fs=6.5, color=C_ARD)

    # warstwa 2: ULN2003 i przetwornica na pokrywie (przesunięte w lewo, X ≤ 26,7)
    rect(ax, ULN_FACE, F_PCB[0], *ULN_Z, fc=C_ULN, ec="k", alpha=0.3, ls="--")
    rect(ax, *F_PCB, *ULN_Z, fc=C_ULN, ec="k")
    rect(ax, FACE_Y, F_PCB[0], *BUCK_Z, fc=C_BUCK, ec="k", alpha=0.3, ls="--")
    rect(ax, *F_PCB, *BUCK_Z, fc=C_BUCK, ec="k")
    rect(ax, *TERM_Y, *TERM_Z, fc=C_BUCK, ec="k", alpha=0.8)
    note(ax, 45, ULN_Z[0] + 4, "ULN", fs=6.5, color=C_ULN)
    note(ax, 44, BUCK_Z[1] - 5, "buck", fs=6.5, color=C_BUCK)
    ax.plot([41.5, 41.5, 33.0, 33.0], [WIREBOX_Z, WIREBOX_Z - 3, WIREBOX_Z - 3, -44],
            ls=":", color=C_MOTOR, lw=1.4)
    ax.add_patch(Circle((DC_Y, DC_Z), m.dc_panel_hole / 2, fc="none", ec="k", ls="--",
                        lw=0.9))

    # IR na prawej ścianie (pierwszy plan)
    ax.add_patch(Polygon(IR_POLY, closed=True, fc=C_IR, ec="k", alpha=0.75, zorder=4))
    ax.plot(D5[1], D5[2], "o", color="k", ms=3, zorder=5)
    for sx, sy, sz in SENSORS.values():
        beam(ax, (D5[1], D5[2]), (sy, sz))
    note(ax, -62, 78, f"IR beam {min(IR_EL.values()):.0f}°…{max(IR_EL.values()):.0f}°\n"
         f"(board tilt {IR_TILT:.0f}° as in v8, X ≈ {D5[0]:.0f}…52)", color=C_IR)

    # opisy warstw
    label(ax, (ARD_PCB_Y[0], -98), "layer 1: Arduino on the rear wall,\n"
          "straight Dupont plugs", (-12, -132), fs=6.5, color=C_ARD, ha="right")
    label(ax, (ARD_PCB_Y[1] + 12, DIG_USED[0]),
          f"straight plugs D3, D8–D11 up to Y {ARD_STRAIGHT_Y:.1f}\n"
          "(pass beside the front boards — see layer views)", (80, -104), fs=6.5,
          color=C_ARD)
    label(ax, (F_PCB[0], -56), "layer 2: ULN2003 + buck on the\nremovable front lid",
          (80, -62), fs=6.5, color=C_LID)
    label(ax, (19, BOX_BOT - 6), "USB-C cable down\n(floor opening)", (-12, -116), fs=6.5,
          ha="right")
    label(ax, (DC_Y, DC_Z + 5.5), "DC jack (left wall)", (80, -15), fs=6.5)
    label(ax, (37, WIREBOX_Z - 3), "motor cable", (80, -28), fs=6.5, color=C_MOTOR)
    label(ax, (sum(IR_YS) / 2, IR_ZS[1] - 6), "IR board outside the right wall",
          (80, 3), fs=6.5, color=C_IR)

    # wymiary i poziomy
    ax.axhline(0, color="#bbb", lw=0.5, zorder=-1)
    ax.plot([-150, 70], [CAM_BASE] * 2, ls=":", color="#555", lw=0.8)
    note(ax, 30, CAM_BASE + 2.5, f"camera base +{CAM_BASE:.0f} (measured)", fs=6.5)
    dim(ax, (0, -127), (LID_OUT, -127), f"≈{LID_OUT:.0f} forward (v8 ≈110)", off=(0, -6))
    dim(ax, (LID_OUT + 6, BOX_BOT), (LID_OUT + 6, PLATE_T),
        f"vertical leg\n≈{PLATE_T - BOX_BOT:.0f}", off=(13, -20), fs=7)
    dim(ax, (HEAD_Y[1], -48), (REAR_Y, -48), f"{REAR_Y - HEAD_Y[1]:.1f}", off=(0, -5),
        fs=6.5, color=C_TRIPOD)
    dim(ax, (LID_OUT + 3, PLATE_T), (LID_OUT + 3, fov_low(LID_OUT)),
        f"{fov_low(LID_OUT) - PLATE_T:.0f}", off=(5, 0), fs=7)

    ax.set_xlim(-240, 195)
    ax.set_ylim(-140, 108)
    ax.set_aspect("equal")
    ax.set_xlabel("Y [mm]  (→ towards the lens / subject)")
    ax.set_ylabel("Z [mm]  (0 = top of the dovetail)")
    ax.grid(alpha=0.2)


# --- widok z góry (Y–X), +X w dół -----------------------------------------------
def top(ax):
    rect(ax, *RAIL_Y, -RAIL_HALF, RAIL_HALF, fc="#bdbdbd", ec="k")
    rect(ax, -232, -200, -12, 12, fc="#757575", ec="k")
    ax.plot([-232, LID_OUT + 5], [0, 0], ls="--", color="k", lw=0.6)

    # aparat (nad prowadnicą — tylko obrysy)
    rect(ax, *CAM_CLAMP_Y, -CAM_CLAMP_HALF, CAM_CLAMP_HALF, fc="#9e9e9e", ec="k")
    rect(ax, CAM_CLAMP_Y[0], CAM_FRONT, -CAM_HALF, CAM_HALF, fc="none", ec="#777",
         ls="--", lw=1.0)
    for _, d, length, ls in LENSES:
        rect(ax, CAM_FRONT, CAM_FRONT + length, -d / 2, d / 2, fc="none", ec="#777",
             ls=ls, lw=0.9)
    note(ax, -177, -45, "camera body\n(above)", fs=6.5, color="#555")
    label(ax, (-40, -39.5), "lens Ø79 (above)", (-120, -66), fs=6.5, color="#555")
    for (sx, sy, _), mk in zip(SENSORS.values(), ("o", "s")):
        ax.plot(sy, sx, mk, color=C_IR, ms=5, zorder=5)

    # statyw (skrajne przednie położenie)
    rect(ax, *TRIPOD_FRONT, -RAIL_HALF, RAIL_HALF, fc="none", ec=C_TRIPOD, ls="--", lw=1.2)
    rect(ax, *HEAD_Y, -HEAD_HALF, HEAD_HALF, fc="none", ec=C_TRIPOD, ls=":")
    label(ax, (HEAD_Y[0] + 5, HEAD_HALF), "tripod head clamp\n(below, front end of travel)",
          (-205, 70), fs=6.5, color=C_TRIPOD)

    # moduł Arca + płyta (= góra obudowy), po lewej poszerzona nad obudową
    rect(ax, *CLAMP_Y, JAW_L, JAW_R, fc=C_BASE, ec="k", alpha=0.9)
    rect(ax, 0, LID_OUT, -V4_HALF_OUT, V4_HALF_OUT, fc=C_BASE, ec="k", alpha=0.55)
    rect(ax, SIDE_Y0, LID_OUT, XL_OUT, -V4_HALF_OUT, fc=C_BASE, ec="k", alpha=0.55)
    rect(ax, REAR_Y, SIDE_Y0, XL_OUT, XR_OUT, fc="none", ec=C_LID, ls="--", lw=1.0)
    rect(ax, *COUP_Y, -COUP_R, COUP_R, fc=C_COUP, ec="k", alpha=0.6, ls=":")
    rect(ax, *WALL_Y, -WALL_HALF, WALL_HALF, fc=C_BASE, ec="k")
    rect(ax, *MOTOR_Y, -MOTOR_R, MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.5, ls=":")
    rect(ax, LID_IN, LID_OUT, XL_OUT, XR_OUT, fc=C_LID, ec="k", alpha=0.6, hatch="///")
    note(ax, -30, 0, "Arca clamp", fs=7)
    for y in (SIDE_Y0 + 4, LID_IN - 4):
        for x in (XL_IN + 2, XR_IN - 2):
            ax.plot(y, x, "o", color="k", ms=3)
    rect(ax, CLAMP_Y[0], 0, JAW_L - 25, JAW_L, fc="none", ec="#b9770e", hatch="\\\\",
         lw=0.5)
    ax.plot(m.lock_screw_y, JAW_L, "o", color="k", ms=4)
    note(ax, -30, JAW_L - 13, "keep free: M4 lock", fs=6.5, color="#b9770e")

    # płytki pod płytą (ukryte): Arduino, wtyki listwy cyfrowej, płytki przednie
    rect(ax, *ARD_PCB_Y, *ARD_X, fc=C_ARD, ec=C_ARD, alpha=0.8, lw=0.6)
    rect(ax, ARD_PCB_Y[1], ARD_STRAIGHT_Y, DIG_X - PLUG, DIG_X + PLUG, fc=C_ARD, ec=C_ARD,
         alpha=0.6, hatch="xx", lw=0.6)
    rect(ax, *F_PCB, *BUCK_X, fc=C_BUCK, ec=C_BUCK, alpha=0.8, lw=0.6)

    # IR i gniazdo DC na ścianach bocznych
    rect(ax, *IR_YS, IR_BACK_X, IR_BACK_X + m.pcb_thickness, fc=C_IR, ec="k")
    for sx, sy, _ in SENSORS.values():
        beam(ax, (D5[1], D5[0]), (sy, sx))
    rect(ax, DC_Y - 6.5, DC_Y + 6.5, XL_OUT - 2.5, XL_OUT, fc="#333", ec="k")

    label(ax, (12, -V4_HALF_OUT - 4), "box widened 8 mm to the left\n(plate too, above the box)",
          (-75, -66), fs=6.5, color=C_LID)
    label(ax, (17, XR_OUT), "rear part under the coupler\n(dashed, Z −26 … −110)",
          (-60, 66), fs=6.5, color=C_LID)
    label(ax, (ARD_STRAIGHT_Y, DIG_X), "digital plugs\n(hidden)", (8, 64), fs=6.5,
          color=C_ARD)
    label(ax, (LID_IN + 1, 20), "front lid", (40, 66), fs=6.5, color=C_LID)
    label(ax, (sum(IR_YS) / 2, IR_BACK_X + 1.6), "IR (as v8)", (62, 52), fs=6.5,
          color=C_IR)
    label(ax, (DC_Y, XL_OUT - 2.5), "DC jack", (52, -62), fs=6.5)

    dim(ax, (LID_OUT + 8, XL_OUT), (LID_OUT + 8, XR_OUT), f"{XR_OUT - XL_OUT:.0f}",
        off=(5, -14), fs=7)
    dim(ax, (0, XL_OUT - 8), (LID_OUT, XL_OUT - 8), f"{LID_OUT:.0f}", fs=7)

    ax.set_xlim(-215, 80)
    ax.set_ylim(-75, 75)
    ax.invert_yaxis()
    ax.set_aspect("equal")
    ax.set_xlabel("Y [mm]")
    ax.set_ylabel("X [mm]  (+ = right side seen from behind the camera)")
    ax.grid(alpha=0.2)


# --- warstwy w widoku zza aparatu (X–Z, „na przestrzał”) -----------------------
def frame_xz(ax):
    rect(ax, XL_OUT, XR_OUT, 0, PLATE_T, fc=C_BASE, ec="k")
    rect(ax, XL_OUT, XR_OUT, BOX_BOT, 0, fc=C_BOX, ec="k", alpha=0.1, lw=1.5)
    rect(ax, XL_IN, XR_IN, FLOOR_IN, 0, fc="none", ec="k", lw=0.5, ls=":")
    rect(ax, -WALL_HALF, WALL_HALF, WALL_BOTTOM, 0, fc=C_BASE, ec="k", alpha=0.3, ls="--")
    ax.plot([-V4_HALF_OUT] * 2, [BOX_BOT, 0], ls="--", color=C_V8, lw=0.9)
    ax.axhline(0, color="#bbb", lw=0.5, zorder=-1)
    dim(ax, (XL_OUT, BOX_BOT - 6), (XR_OUT, BOX_BOT - 6),
        f"{XR_OUT - XL_OUT:.0f}  (variant 4: {2 * V4_HALF_OUT:.0f})", fs=7)
    ax.set_xlim(-60, 82)
    ax.set_ylim(-125, 14)
    ax.set_aspect("equal")
    ax.set_xlabel("X [mm]")
    ax.set_ylabel("Z [mm]")
    ax.grid(alpha=0.2)


def plugs(ax, **kw):
    for x, (z0, z1) in ((DIG_X, DIG_USED), (PWR_X, PWR_USED)):
        rect(ax, x - PLUG, x + PLUG, z0, z1, hatch="xx", **kw)


def layer1(ax):
    frame_xz(ax)
    rect(ax, XL_OUT, XR_OUT, BOX_BOT, CEIL_TOP, fc=C_BOX, ec="k", alpha=0.3)
    ax.add_patch(Circle((0, AXIS_Z), COUP_R, fc=C_COUP, ec="k", alpha=0.8))
    rect(ax, -HEAD_HALF, HEAD_HALF, HEAD_BOT, HEAD_TOP, fc="none", ec=C_TRIPOD, ls="--")

    rect(ax, *ARD_X, ARD_Z0, ARD_Z1, fc=C_ARD, ec="k", alpha=0.45)
    rect(ax, DIG_X - 1.3, DIG_X + 1.3, *DIG_Z, fc="k", ec="k")
    rect(ax, PWR_X - 1.3, PWR_X + 1.3, *PWR_Z, fc="k", ec="k")
    plugs(ax, fc=C_ARD, ec="k", lw=0.8)
    rect(ax, USB_X - 4.5, USB_X + 4.5, ARD_Z0 - 1.5, ARD_Z0 + 7, fc="#555", ec="k")
    rect(ax, JACK_X - 4.5, JACK_X + 4.5, ARD_Z0, ARD_Z0 + 14, fc="#333", ec="k", alpha=0.7)
    for hx, hz in ARD_HOLES:
        ax.add_patch(Circle((hx, hz), 1.7, fc="w", ec="k", lw=0.8))
    rect(ax, USB_X - 7, USB_X + 7, BOX_BOT - 0.01, FLOOR_IN + 0.01, fc="w", ec="k", lw=0.6)
    ax.annotate("", xy=(USB_X, BOX_BOT - 12), xytext=(USB_X, ARD_Z0 - 1.5),
                arrowprops=dict(arrowstyle="->", color="k", lw=0.9))

    note(ax, sum(ARD_X) / 2, -62, "Arduino\nUNO R4 WiFi\n68.6 × 53.3", fs=7, color=C_ARD)
    label(ax, (DIG_X + PLUG, sum(DIG_USED) / 2), "straight plugs\nD3, D8–D11\n"
          "(header at the\nright wall)", (42, -46), fs=6.5, color=C_ARD)
    label(ax, (PWR_X - PLUG, sum(PWR_USED) / 2), "5V, GND,\nVIN\n(straight)",
          (-57, -66), fs=6.5, color=C_ARD)
    label(ax, (USB_X + 4.5, ARD_Z0 + 3), "USB-C → floor\nopening", (42, -100), fs=6.5)
    label(ax, (XR_OUT, CEIL_TOP - 1), f"ceiling Z {CEIL_TOP:.0f} under the\n"
          "coupler and motor wall", (42, -22), fs=6.5, color=C_LID)
    label(ax, (HEAD_HALF, HEAD_BOT + 3), "head clamp: behind\nthe rear wall\n(Y ≤ 4.5)",
          (42, -76), fs=6.5, color=C_TRIPOD)
    label(ax, (ARD_HOLES[2][0], ARD_HOLES[2][1]), "4 × M3 through\nthe rear wall",
          (42, 4), fs=6.5)
    label(ax, (JACK_X - 4.5, ARD_Z0 + 10), "Arduino DC jack\n(unused)", (-57, -98),
          fs=6)
    label(ax, (-V4_HALF_OUT, -30), "variant 4\nleft wall", (-57, -36), fs=6,
          color=C_V8)
    note(ax, 0, AXIS_Z, "coupler", fs=6, color="k")


def layer2(ax):
    frame_xz(ax)
    rect(ax, XL_IN, XR_IN, FLOOR_IN, 0, fc=C_LID, ec="none", alpha=0.12)
    ax.add_patch(Circle((0, MOTOR_ZC), MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.8))
    for x in (-EAR_X, EAR_X):
        ax.add_patch(Circle((x, MOTOR_ZC), m.motor_ear_radius, fc=C_MOTOR, ec="k",
                            alpha=0.8))
    rect(ax, -WIREBOX_HALF, WIREBOX_HALF, WIREBOX_Z, MOTOR_ZC - MOTOR_R + 3, fc=C_MOTOR,
         ec="k", alpha=0.6)
    ax.plot([0, 0], [WIREBOX_Z, ULN_Z[1] - 4], ls=":", color=C_MOTOR, lw=1.6)

    # pas wolny na proste wtyki listwy cyfrowej + rzut wtyków Arduino (za płytkami)
    rect(ax, FRONT_X1, XR_IN, FLOOR_IN, CEIL_TOP, fc=C_ARD, ec=C_ARD, alpha=0.1, ls=":")
    rect(ax, *ARD_X, ARD_Z0, ARD_Z1, fc="none", ec=C_ARD, ls=":", lw=0.9)
    plugs(ax, fc="none", ec=C_ARD, lw=0.9, ls="--")

    rect(ax, *ULN_X, *ULN_Z, fc=C_ULN, ec="k", alpha=0.45)
    rect(ax, *BUCK_X, *BUCK_Z, fc=C_BUCK, ec="k", alpha=0.45)
    rect(ax, *TERM_X, *TERM_Z, fc=C_BUCK, ec="k", alpha=0.9)
    rect(ax, *WIRE_ZONE_X, *BUCK_Z, fc="none", ec="#555", hatch="..", lw=0.4)
    note(ax, sum(ULN_X) / 2, sum(ULN_Z) / 2, "ULN2003\n35 × 32", fs=7, color=C_ULN)
    note(ax, sum(BUCK_X) / 2 + 4, sum(BUCK_Z) / 2, "buck\nSBC-Buck02\n46 × 31", fs=7,
         color=C_BUCK)

    rect(ax, XL_OUT - 2.5, XL_OUT, DC_Z - 6.5, DC_Z + 6.5, fc="#333", ec="k")
    rect(ax, XL_IN, XL_IN + DC_BODY, DC_Z - 5.5, DC_Z + 5.5, fc="none", ec="#333",
         ls="--", lw=0.9)

    rect(ax, IR_BACK_X, IR_BACK_X + m.pcb_thickness, *IR_ZS, fc=C_IR, ec="k")
    ax.plot(D5[0], D5[2], "o", color="k", ms=3)
    ax.annotate("", xy=(D5[0] + 5, 13), xytext=(D5[0], D5[2]),
                arrowprops=dict(arrowstyle="->", color=C_IR, lw=1.1, ls="--"))

    dim(ax, (WIRE_ZONE_X[0], BUCK_Z[0] + 4), (WIRE_ZONE_X[1], BUCK_Z[0] + 4),
        f"{WIRE_ZONE_X[1] - WIRE_ZONE_X[0]:.0f}", fs=6.5)
    dim(ax, (FRONT_X1, -100), (XR_IN, -100), f"{XR_IN - FRONT_X1:.1f}", off=(0, -4),
        fs=6, color=C_ARD)
    label(ax, (XR_IN - 2, -88), "free strip: straight\nplugs of the digital\n"
          "header (dashed,\nbehind the boards)", (42, -98), fs=6.5, color=C_ARD)
    label(ax, (PWR_X, PWR_USED[1]), "5V/GND/VIN plugs\nabove the buck", (-57, -36),
          fs=6.5, color=C_ARD)
    label(ax, (TERM_X[0], sum(TERM_Z) / 2), "terminal → wire zone\n(wired on the bench)",
          (-14, -119), fs=6.5, color=C_BUCK)
    label(ax, (XL_OUT - 2.5, DC_Z), "DC jack\n9–24 V", (-58, -62), fs=6.5)
    label(ax, (0, WIREBOX_Z - 3), f"motor cable, {CABLE_GAP:.1f} mm gap\nunder the motor",
          (42, -44), fs=6.5, color=C_MOTOR)
    label(ax, (ULN_X[1] - 4, ULN_Z[0] + 6), "boards moved left;\nscrews from outside\n"
          "the lid", (42, -70), fs=6.5, color=C_LID)
    label(ax, (IR_BACK_X + 1.6, IR_ZS[0] + 4), "IR board outside the\nright wall, beam ↑ to\n"
          "the camera grip", (45, -26), fs=6.5, color=C_IR)
    label(ax, (WALL_HALF, -6), "motor wall\n(dashed)", (52, 1), fs=6.5, color="#b9770e")


NOTES = (
    f"Variant 4b ('L') + straight plugs everywhere (existing IR and ULN2003 wires); side view, overhang ≈{LID_OUT:.0f} mm and front corner "
    f"{fov_low(LID_OUT) - PLATE_T:.0f} mm below the lower frame edge — all as variant 4\n"
    f"                 + Arduino moved to the right wall: digital-header plugs (to Y {ARD_STRAIGHT_Y:.1f}) run in a free {XR_IN - FRONT_X1:.1f} mm strip beside "
    "ULN2003 + buck, 5V/GND/VIN plugs sit above the buck; every useful pin can take a straight plug\n"
    f"                 + box widened by 8 mm on the LEFT only (width ≈{XR_OUT - XL_OUT:.0f}, +IR ≈{IR_BACK_X + 3 - XL_OUT:.0f}); right wall and IR exactly as v8 "
    f"(tilt {IR_TILT:.0f}°, deviation ≈5°); buck wire zone {WIRE_ZONE_X[1] - WIRE_ZONE_X[0]:.0f} mm; 3 printed parts\n"
    f"                 − leg reaches {BOX_BOT:.0f} below the dovetail top: lens axis ≥ ≈{LENS_AXIS - BOX_BOT:.0f} mm above a table under the rig; "
    f"rear wall {REAR_Y - HEAD_Y[1]:.1f} mm in front of the head clamp; plate widened over the box (left side)\n"
    f"Alternative:     keep width {2 * V4_HALF_OUT:.0f} and put the layers face to face → lid at Y ≈{ALT_LID_OUT:.0f} "
    f"(front corner only {fov_low(ALT_LID_OUT) - PLATE_T:.0f} mm below the frame edge)\n"
    f"To measure:      ULN2003 height with straight plugs (assumed {m.uln_parts:.0f}), Dupont plug length "
    f"({m.dupont_top:.1f} + {m.dupont_bend:.0f} bend), tripod head + knobs, USB-C plug (floor opening)."
)


def main():
    fig = plt.figure(figsize=(17, 14.5))
    gs = GridSpec(2, 3, figure=fig, height_ratios=[1.2, 1], width_ratios=[1.45, 1, 1])
    ax_s = fig.add_subplot(gs[0, :])
    ax_t = fig.add_subplot(gs[1, 0])
    ax_1 = fig.add_subplot(gs[1, 1])
    ax_2 = fig.add_subplot(gs[1, 2])
    side(ax_s)
    ax_s.set_title("Side view (from +X)", fontsize=10)
    top(ax_t)
    ax_t.set_title("Top view (camera shown as outlines)", fontsize=10)
    layer1(ax_1)
    ax_1.set_title("Layer 1 – rear wall: Arduino\n(view from behind the camera, X-ray)",
                   fontsize=10)
    layer2(ax_2)
    ax_2.set_title("Layer 2 – front lid: ULN2003 + buck\n(view from behind the camera, X-ray)",
                   fontsize=10)
    fig.suptitle("Variant 4b – 'L' with straight Dupont plugs: box 8 mm wider, "
                 "boards staggered across the rail", fontsize=13, weight="bold")
    fig.text(0.01, 0.005, NOTES, fontsize=8.1, va="bottom", family="monospace")
    fig.tight_layout(rect=(0, 0.085, 1, 0.97))
    fig.savefig(OUT / "wariant4b.png", dpi=110)
    plt.close(fig)
    print(OUT / "wariant4b.png")

    print(f"IR D5 at X {D5[0]:.1f}, Y {D5[1]:.1f}, Z {D5[2]:.1f}; board tilt {IR_TILT:.0f}°")
    for k, s in SENSORS.items():
        print(f"  {k}: elevation {IR_EL[k]:.1f}° (deviation {abs(IR_EL[k] - IR_TILT):.1f}°),"
              f" azimuth {ir_azimuth(s):+.1f}°")
    print(f"Overhang {LID_OUT:.1f} (alternative {ALT_LID_OUT:.1f}, frame edge "
          f"{fov_low(ALT_LID_OUT):+.1f}); box X {XL_OUT:.1f}…{XR_OUT:.1f} "
          f"(width {XR_OUT - XL_OUT:.1f}), Z {BOX_BOT:.1f}…0")
    print(f"Arduino X {ARD_X[0]:.2f}…{ARD_X[1]:.2f}; digital header X {DIG_X:.2f}, "
          f"plugs Z {DIG_USED[0]:.1f}…{DIG_USED[1]:.1f}, to Y {ARD_STRAIGHT_Y:.1f}; "
          f"power header X {PWR_X:.2f}, plugs Z {PWR_USED[0]:.1f}…{PWR_USED[1]:.1f}")
    print(f"Front boards X ≤ {FRONT_X1:.2f} (strip {XR_IN - FRONT_X1:.2f}); ULN X "
          f"{ULN_X[0]:.1f}…{ULN_X[1]:.1f}, face Y {ULN_FACE:.1f} (Arduino parts "
          f"{ARD_PARTS_Y:.1f}); buck X {BUCK_X[0]:.1f}…{BUCK_X[1]:.1f}, face {FACE_Y:.1f} "
          f"(Arduino jack {ARD_JACK_Y:.1f}); wire zone {WIRE_ZONE_X[1] - WIRE_ZONE_X[0]:.1f}")


if __name__ == "__main__":
    main()
