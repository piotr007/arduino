"""Szkic poglądowy wariantu 4 („L”) napędu na W-200 (nie CAD).

Wariant 1 / v8, ale elektronika obrócona do pionu. Poziomy odcinek „L” to
sprawdzony zacisk Arca + ściana silnika, a pionowy odcinek pod silnikiem to
obudowa z płytkami ustawionymi w poprzek prowadnicy (płaszczyzny X–Z):
Arduino na tylnej ścianie, ULN2003 i przetwornica na zdejmowanej przedniej
pokrywie. Opisy na rysunku są po angielsku (prośba użytkownika).
Wymiary wspólne z modelem biorę z `naped_model.py`.

Układ jak w modelu: Y wzdłuż prowadnicy (Y = 0 czoło, obiektyw patrzy w +Y),
X + w prawo zza aparatu, Z = 0 górna płaszczyzna jaskółki.

Uruchom z `modele_konstrukcyjne/`:
    ../../../cadquery_models/.venv/bin/python naped_przedni/szkice/szkic_wariantu4.py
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

# --- wariant 4: pionowa obudowa pod silnikiem ----------------------------------
WALL = m.wall
HALF_IN = 33.5                  # przetwornica 46 + strefa przewodów 20,5
HALF_OUT = HALF_IN + WALL
REAR_Y = 10.0                   # tylna ściana dolnej części (przed zaciskiem głowicy)
REAR_IN = REAR_Y + WALL
SIDE_Y0 = m.inner_rear          # górna część ścian bocznych od Y 24 (śruby sprzęgła z boku)
CEIL_TOP = -26.0                # strop tylnej części: pod sprzęgłem i ścianą silnika
CEIL_IN = CEIL_TOP - WALL
FLOOR_IN = -108.0
BOX_BOT = FLOOR_IN - WALL

# Warstwa 1: Arduino na tylnej ścianie, elementami do przodu, USB-C w dół.
# Płytka: x (długość, 0 przy USB-C) → Z w górę, y (0 przy listwie zasilania) → X.
ARD_POST = 3.0
ARD_PCB_Y = (REAR_IN + ARD_POST, REAR_IN + ARD_POST + m.arduino_thickness)
ARD_RA_Y = ARD_PCB_Y[1] + m.arduino_header_height + 3.5   # wtyki Dupont 90°
ARD_STRAIGHT_Y = ARD_PCB_Y[1] + m.dupont_top + m.dupont_bend
ARD_JACK_Y = ARD_PCB_Y[1] + 11.0
ARD_X = (-m.arduino_width / 2, m.arduino_width / 2)
ARD_Z0 = FLOOR_IN + 3.0                           # krawędź z USB-C i gniazdem DC
ARD_Z1 = ARD_Z0 + m.arduino_length
DIG_X = ARD_X[0] + 50.8                           # listwa cyfrowa (D3 IR, D8–D11 ULN)
PWR_X = ARD_X[0] + 2.54                           # listwa zasilania (VIN, GND)
DIG_Z = (ARD_Z0 + m.dupont_right_x[0], ARD_Z0 + m.dupont_right_x[1])
PWR_Z = (ARD_Z0 + m.dupont_left_x[0], ARD_Z0 + m.dupont_left_x[1])
USB_X = ARD_X[0] + m.usb_c_center_y
JACK_X = ARD_X[0] + m.jack_center_y
ARD_HOLES = [(ARD_X[0] + y, ARD_Z0 + x) for x, y in m.arduino_holes]

# Warstwa 2: ULN2003 i przetwornica na przedniej pokrywie, elementami do tyłu.
WIRE_GAP = 6.0                                    # między warstwami, na przewody
FACE_Y = ARD_RA_Y + WIRE_GAP
F_PCB = (FACE_Y + m.buck_parts, FACE_Y + m.buck_parts + m.buck_pcb)
LID_IN = F_PCB[1] + m.buck_post_height
LID_OUT = LID_IN + WALL
CABLE_GAP = 5.5                                   # pod puszką przewodu silnika
ULN_Z = (WIREBOX_Z - CABLE_GAP - m.uln_width, WIREBOX_Z - CABLE_GAP)
ULN_X = (HALF_IN - 0.5 - m.uln_length, HALF_IN - 0.5)
ULN_FACE_RA = F_PCB[0] - 15.0                     # listwa kątowa / przewody
ULN_FACE_STRAIGHT = F_PCB[0] - m.uln_parts
BUCK_Z = (ULN_Z[0] - 3.0 - m.buck_width, ULN_Z[0] - 3.0)
BUCK_X = (HALF_IN - 0.5 - m.buck_length, HALF_IN - 0.5)   # zacisk po lewej (X−)
TERM_X = (BUCK_X[0] + m.buck_terminal[0], BUCK_X[0] + m.buck_terminal[1])
TERM_Z = (BUCK_Z[1] - m.buck_terminal[3], BUCK_Z[1] - m.buck_terminal[2])
TERM_Y = (F_PCB[0] - m.buck_terminal_height, F_PCB[0])
WIRE_ZONE_X = (-HALF_IN, BUCK_X[0])
DC_Y, DC_Z = 44.0, -52.0                          # gniazdo DC w lewej ścianie
DC_BODY = m.dc_panel_depth

# IR jak w v8: płytka na zewnątrz prawej ściany, pochylona 27°, D5 z tyłu u góry.
IR_TILT = m.ir_beam_elevation
IR_BACK_X = HALF_OUT + m.ir_standoff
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
assert ARD_RA_Y + WIRE_GAP <= ULN_FACE_RA, "wtyki Arduino ↔ ULN"
assert ULN_Z[1] < WIREBOX_Z, "ULN pod puszką przewodu silnika"
assert BUCK_Z[0] > FLOOR_IN and ARD_Z0 - 1.5 > FLOOR_IN, "płytki nad dnem"
assert LID_IN > MOTOR_Y[1] + 3, "pokrywa przed silnikiem"
assert REAR_Y - HEAD_Y[1] >= 5, "tylna ściana przed zaciskiem głowicy"
assert DC_Y - 5.5 > ARD_RA_Y and DC_Z - 5.5 > BUCK_Z[1], "gniazdo DC wolne"
assert -HALF_IN + DC_BODY < ULN_X[0], "korpus gniazda DC obok ULN"
assert IR_YS[0] > SIDE_Y0, "płytka IR na górnej części prawej ściany"
assert WIRE_ZONE_X[1] - WIRE_ZONE_X[0] >= 20, "strefa przewodów przy zacisku"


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

    # porównanie z v8
    rect(ax, m.y_rear, m.y_front, m.box_bottom, PLATE_T, fc="none", ec=C_V8, ls="--",
         lw=1.0)
    note(ax, 112, -40, "v8 box ≈ variant 1\n(dashed, for comparison)", color=C_V8)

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

    # pionowa obudowa (L)
    ax.add_patch(Polygon([(SIDE_Y0, 0), (LID_OUT, 0), (LID_OUT, BOX_BOT),
                          (REAR_Y, BOX_BOT), (REAR_Y, CEIL_TOP), (SIDE_Y0, CEIL_TOP)],
                         closed=True, fc=C_BOX, ec="k", alpha=0.15, lw=1.6))
    rect(ax, REAR_Y, REAR_IN, BOX_BOT, CEIL_TOP, fc=C_BOX, ec="k", alpha=0.6)
    rect(ax, REAR_Y, SIDE_Y0, CEIL_IN, CEIL_TOP, fc=C_BOX, ec="k", alpha=0.6)
    rect(ax, REAR_Y, LID_IN, BOX_BOT, FLOOR_IN, fc=C_BOX, ec="k", alpha=0.6)
    rect(ax, LID_IN, LID_OUT, BOX_BOT, 0, fc=C_LID, ec="k", alpha=0.7, hatch="///")

    # warstwa 1: Arduino (krawędzią)
    rect(ax, REAR_IN, ARD_PCB_Y[0], ARD_Z0 + 10, ARD_Z0 + 16, fc=C_BOX, ec="k")
    rect(ax, REAR_IN, ARD_PCB_Y[0], ARD_Z1 - 16, ARD_Z1 - 10, fc=C_BOX, ec="k")
    rect(ax, *ARD_PCB_Y, ARD_Z0, ARD_Z1, fc=C_ARD, ec="k")
    rect(ax, ARD_PCB_Y[1], ARD_RA_Y, ARD_Z0, ARD_Z1, fc=C_ARD, ec=C_ARD, alpha=0.15,
         ls="--", lw=0.8)
    rect(ax, ARD_PCB_Y[1], ARD_PCB_Y[1] + 3.3, ARD_Z0 - 1.5, ARD_Z0 + 7, fc="#555",
         ec="k", lw=0.8)
    rect(ax, 13.0, 25.0, BOX_BOT - 0.01, FLOOR_IN + 0.01, fc="w", ec="k", lw=0.6)
    ax.annotate("", xy=(19, BOX_BOT - 9), xytext=(19, ARD_Z0 - 1.5),
                arrowprops=dict(arrowstyle="->", color="k", lw=0.9))
    note(ax, sum(ARD_PCB_Y) / 2 + 6, -70, "Arduino", fs=6.5, color=C_ARD)

    # warstwa 2: ULN2003 i przetwornica na pokrywie
    rect(ax, ULN_FACE_RA, F_PCB[0], *ULN_Z, fc=C_ULN, ec="k", alpha=0.3, ls="--")
    rect(ax, *F_PCB, *ULN_Z, fc=C_ULN, ec="k")
    rect(ax, FACE_Y, F_PCB[0], *BUCK_Z, fc=C_BUCK, ec="k", alpha=0.3, ls="--")
    rect(ax, *F_PCB, *BUCK_Z, fc=C_BUCK, ec="k")
    rect(ax, *TERM_Y, *TERM_Z, fc=C_BUCK, ec="k", alpha=0.8)
    note(ax, 44, sum(ULN_Z) / 2, "ULN", fs=6.5, color=C_ULN)
    note(ax, 44, BUCK_Z[1] - 5, "buck", fs=6.5, color=C_BUCK)
    rect(ax, ARD_RA_Y, FACE_Y, FLOOR_IN, ULN_Z[1], fc="none", ec="#555", hatch="..",
         lw=0.4)
    ax.plot([41.5, 41.5, 33.0, 33.0], [WIREBOX_Z, WIREBOX_Z - 3, WIREBOX_Z - 3, -60],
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
          "parts + 90° plugs facing forward", (-12, -132), fs=6.5, color=C_ARD, ha="right")
    label(ax, (F_PCB[0], -56), "layer 2: ULN2003 + buck on the\nremovable front lid",
          (80, -62), fs=6.5, color=C_LID)
    label(ax, (32, -95), f"wire gap {WIRE_GAP:.0f}", (80, -88), fs=6.5)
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

    # moduł Arca + płyta (= góra obudowy)
    rect(ax, *CLAMP_Y, JAW_L, JAW_R, fc=C_BASE, ec="k", alpha=0.9)
    rect(ax, 0, LID_OUT, -HALF_OUT, HALF_OUT, fc=C_BASE, ec="k", alpha=0.55)
    rect(ax, REAR_Y, SIDE_Y0, -HALF_OUT, HALF_OUT, fc="none", ec=C_LID, ls="--", lw=1.0)
    rect(ax, *COUP_Y, -COUP_R, COUP_R, fc=C_COUP, ec="k", alpha=0.6, ls=":")
    rect(ax, *WALL_Y, -WALL_HALF, WALL_HALF, fc=C_BASE, ec="k")
    rect(ax, *MOTOR_Y, -MOTOR_R, MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.5, ls=":")
    rect(ax, LID_IN, LID_OUT, -HALF_OUT, HALF_OUT, fc=C_LID, ec="k", alpha=0.6, hatch="///")
    note(ax, -30, 0, "Arca clamp", fs=7)
    for y in (SIDE_Y0 + 4, LID_IN - 4):
        for x in (-HALF_IN + 2, HALF_IN - 2):
            ax.plot(y, x, "o", color="k", ms=3)
    rect(ax, CLAMP_Y[0], 0, JAW_L - 25, JAW_L, fc="none", ec="#b9770e", hatch="\\\\",
         lw=0.5)
    ax.plot(m.lock_screw_y, JAW_L, "o", color="k", ms=4)
    note(ax, -30, JAW_L - 13, "keep free: M4 lock", fs=6.5, color="#b9770e")

    # IR i gniazdo DC na ścianach bocznych
    rect(ax, *IR_YS, IR_BACK_X, IR_BACK_X + m.pcb_thickness, fc=C_IR, ec="k")
    for sx, sy, _ in SENSORS.values():
        beam(ax, (D5[1], D5[0]), (sy, sx))
    rect(ax, DC_Y - 6.5, DC_Y + 6.5, -HALF_OUT - 2.5, -HALF_OUT, fc="#333", ec="k")

    label(ax, (40, -20), "plate = top of the box", (8, -66), fs=6.5)
    label(ax, (17, HALF_OUT), "rear part under the coupler\n(dashed, Z −26 … −110)",
          (-60, 66), fs=6.5, color=C_LID)
    label(ax, (LID_IN + 1, 20), "front lid", (30, 66), fs=6.5, color=C_LID)
    label(ax, (sum(IR_YS) / 2, IR_BACK_X + 1.6), "IR board (as v8)", (52, 58), fs=6.5,
          color=C_IR)
    label(ax, (DC_Y, -HALF_OUT - 2.5), "DC jack", (52, -58), fs=6.5)

    dim(ax, (LID_OUT + 8, -HALF_OUT), (LID_OUT + 8, HALF_OUT), f"{2 * HALF_OUT:.0f}",
        off=(5, -12), fs=7)
    dim(ax, (0, -HALF_OUT - 8), (LID_OUT, -HALF_OUT - 8), f"{LID_OUT:.0f}", fs=7)

    ax.set_xlim(-215, 80)
    ax.set_ylim(-75, 75)
    ax.invert_yaxis()
    ax.set_aspect("equal")
    ax.set_xlabel("Y [mm]")
    ax.set_ylabel("X [mm]  (+ = right side seen from behind the camera)")
    ax.grid(alpha=0.2)


# --- warstwy w widoku zza aparatu (X–Z, „na przestrzał”) -----------------------
def frame_xz(ax):
    rect(ax, -HALF_OUT, HALF_OUT, 0, PLATE_T, fc=C_BASE, ec="k")
    rect(ax, -HALF_OUT, HALF_OUT, BOX_BOT, 0, fc=C_BOX, ec="k", alpha=0.1, lw=1.5)
    rect(ax, -HALF_IN, HALF_IN, FLOOR_IN, 0, fc="none", ec="k", lw=0.5, ls=":")
    rect(ax, -WALL_HALF, WALL_HALF, WALL_BOTTOM, 0, fc=C_BASE, ec="k", alpha=0.3, ls="--")
    ax.axhline(0, color="#bbb", lw=0.5, zorder=-1)
    dim(ax, (-HALF_OUT, BOX_BOT - 6), (HALF_OUT, BOX_BOT - 6), f"{2 * HALF_OUT:.0f}",
        fs=7)
    ax.set_xlim(-50, 80)
    ax.set_ylim(-125, 14)
    ax.set_aspect("equal")
    ax.set_xlabel("X [mm]")
    ax.set_ylabel("Z [mm]")
    ax.grid(alpha=0.2)


def layer1(ax):
    frame_xz(ax)
    rect(ax, -HALF_OUT, HALF_OUT, BOX_BOT, CEIL_TOP, fc=C_BOX, ec="k", alpha=0.3)
    ax.add_patch(Circle((0, AXIS_Z), COUP_R, fc=C_COUP, ec="k", alpha=0.8))
    rect(ax, -HEAD_HALF, HEAD_HALF, HEAD_BOT, HEAD_TOP, fc="none", ec=C_TRIPOD, ls="--")

    rect(ax, *ARD_X, ARD_Z0, ARD_Z1, fc=C_ARD, ec="k", alpha=0.45)
    rect(ax, DIG_X - 1.3, DIG_X + 1.3, *DIG_Z, fc="k", ec="k")
    rect(ax, PWR_X - 1.3, PWR_X + 1.3, *PWR_Z, fc="k", ec="k")
    rect(ax, DIG_X - 10, DIG_X - 1.3, DIG_Z[0], DIG_Z[1], fc="#5d6d7e", ec="k", alpha=0.5)
    rect(ax, PWR_X + 1.3, PWR_X + 10, *PWR_Z, fc="#5d6d7e", ec="k", alpha=0.5)
    rect(ax, USB_X - 4.5, USB_X + 4.5, ARD_Z0 - 1.5, ARD_Z0 + 7, fc="#555", ec="k")
    rect(ax, JACK_X - 4.5, JACK_X + 4.5, ARD_Z0, ARD_Z0 + 14, fc="#333", ec="k", alpha=0.7)
    for hx, hz in ARD_HOLES:
        ax.add_patch(Circle((hx, hz), 1.7, fc="w", ec="k", lw=0.8))
    rect(ax, USB_X - 7, USB_X + 7, BOX_BOT - 0.01, FLOOR_IN + 0.01, fc="w", ec="k", lw=0.6)
    ax.annotate("", xy=(USB_X, BOX_BOT - 12), xytext=(USB_X, ARD_Z0 - 1.5),
                arrowprops=dict(arrowstyle="->", color="k", lw=0.9))

    note(ax, 0, -60, "Arduino\nUNO R4 WiFi\n68.6 × 53.3", fs=7, color=C_ARD)
    label(ax, (DIG_X, DIG_Z[1] - 4), "digital header:\nD3 → IR, D8–D11 → ULN\n"
          "(90° Dupont plugs)", (40, -42), fs=6.5)
    label(ax, (PWR_X + 6, PWR_Z[0] + 3), "VIN, GND\n(90° plugs)", (-8, -95), fs=6.5)
    label(ax, (USB_X + 4.5, ARD_Z0 + 3), "USB-C → floor\nopening", (40, -100), fs=6.5)
    label(ax, (HALF_OUT, CEIL_TOP - 1), f"ceiling Z {CEIL_TOP:.0f} under the\n"
          "coupler and motor wall", (40, -22), fs=6.5, color=C_LID)
    label(ax, (HEAD_HALF, HEAD_BOT + 3), "head clamp: behind the\nrear wall (Y ≤ 4.5)",
          (40, -66), fs=6.5, color=C_TRIPOD)
    label(ax, (ARD_HOLES[2][0], ARD_HOLES[2][1]), "4 × M3 through\nthe rear wall",
          (40, 4), fs=6.5)
    label(ax, (JACK_X - 4.5, ARD_Z0 + 10), "Arduino DC jack\n(unused)", (-48, -117),
          fs=6)
    note(ax, 0, AXIS_Z, "coupler", fs=6, color="k")


def layer2(ax):
    frame_xz(ax)
    rect(ax, -HALF_IN, HALF_IN, FLOOR_IN, 0, fc=C_LID, ec="none", alpha=0.12)
    ax.add_patch(Circle((0, MOTOR_ZC), MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.8))
    for x in (-EAR_X, EAR_X):
        ax.add_patch(Circle((x, MOTOR_ZC), m.motor_ear_radius, fc=C_MOTOR, ec="k",
                            alpha=0.8))
    rect(ax, -WIREBOX_HALF, WIREBOX_HALF, WIREBOX_Z, MOTOR_ZC - MOTOR_R + 3, fc=C_MOTOR,
         ec="k", alpha=0.6)
    ax.plot([0, 0, ULN_X[0] + 6, ULN_X[0] + 6],
            [WIREBOX_Z, WIREBOX_Z - 3, WIREBOX_Z - 3, ULN_Z[1] - 4], ls=":", color=C_MOTOR,
            lw=1.6)

    rect(ax, *ULN_X, *ULN_Z, fc=C_ULN, ec="k", alpha=0.45)
    rect(ax, *BUCK_X, *BUCK_Z, fc=C_BUCK, ec="k", alpha=0.45)
    rect(ax, *TERM_X, *TERM_Z, fc=C_BUCK, ec="k", alpha=0.9)
    rect(ax, *WIRE_ZONE_X, *BUCK_Z, fc="none", ec="#555", hatch="..", lw=0.4)
    note(ax, sum(ULN_X) / 2, sum(ULN_Z) / 2, "ULN2003\n35 × 32", fs=7, color=C_ULN)
    note(ax, sum(BUCK_X) / 2 + 4, sum(BUCK_Z) / 2, "buck\nSBC-Buck02\n46 × 31", fs=7,
         color=C_BUCK)

    rect(ax, -HALF_OUT - 2.5, -HALF_OUT, DC_Z - 6.5, DC_Z + 6.5, fc="#333", ec="k")
    rect(ax, -HALF_IN, -HALF_IN + DC_BODY, DC_Z - 5.5, DC_Z + 5.5, fc="none", ec="#333",
         ls="--", lw=0.9)

    rect(ax, IR_BACK_X, IR_BACK_X + m.pcb_thickness, *IR_ZS, fc=C_IR, ec="k")
    ax.plot(D5[0], D5[2], "o", color="k", ms=3)
    ax.annotate("", xy=(D5[0] + 5, 13), xytext=(D5[0], D5[2]),
                arrowprops=dict(arrowstyle="->", color=C_IR, lw=1.1, ls="--"))

    dim(ax, (WIRE_ZONE_X[0], BUCK_Z[0] + 4), (WIRE_ZONE_X[1], BUCK_Z[0] + 4),
        f"{WIRE_ZONE_X[1] - WIRE_ZONE_X[0]:.1f}", fs=6.5)
    label(ax, (TERM_X[0], sum(TERM_Z) / 2), "terminal → wire zone\n(wired on the bench)",
          (-8, -118), fs=6.5, color=C_BUCK)
    label(ax, (-HALF_OUT - 2.5, DC_Z), "DC jack\n9–24 V", (-48, -80), fs=6.5)
    note(ax, -17, -66, "wiring,\nGND star", fs=6.5, color="#555")
    label(ax, (ULN_X[0] + 6, WIREBOX_Z - 3),
          f"motor cable, {CABLE_GAP:.1f} mm gap\nunder the motor", (40, -44), fs=6.5,
          color=C_MOTOR)
    label(ax, (ULN_X[1], ULN_Z[0] + 6), "screws from outside\nthe lid (easy access)",
          (40, -78), fs=6.5, color=C_LID)
    label(ax, (IR_BACK_X + 1.6, IR_ZS[0] + 4), "IR board outside the\nright wall, beam ↑ to\n"
          "the camera grip", (45, -26), fs=6.5, color=C_IR)
    label(ax, (WALL_HALF, -6), "motor wall\n(dashed)", (52, 1), fs=6.5, color="#b9770e")


NOTES = (
    f"Variant 4 ('L')  + forward overhang ≈{LID_OUT:.0f} mm (v8 / variant 1 ≈110, variant 3 ≈51); nothing above the plate (+5): front corner "
    f"{fov_low(LID_OUT) - PLATE_T:.0f} mm below the lower frame edge, v8 corner is in the frame\n"
    f"                 + proven Arca clamp + motor wall unchanged (plate only shortened); width ≈{2 * HALF_OUT:.0f} (+IR ≈{IR_BACK_X + 3 + HALF_OUT:.0f}); "
    f"IR exactly as in v8 (tilt {IR_TILT:.0f}°, deviation ≈5°); 3 printed parts (clamp module, box, front lid)\n"
    "                 + boards stand across the rail in two layers: Arduino on the rear wall (USB-C down through the floor), ULN2003 + buck on the "
    "removable front lid (fitted on the bench)\n"
    f"                 − the leg reaches {BOX_BOT:.0f} below the dovetail top (v8 {m.box_bottom:.0f}): lens axis must be ≥ ≈{LENS_AXIS - BOX_BOT:.0f} mm above a "
    f"table under the rig; rear wall only {REAR_Y - HEAD_Y[1]:.1f} mm in front of the head clamp at the front end of travel\n"
    "Requirements:    90° Dupont plugs on the Arduino; ULN2003 with a 90° header or soldered wires (the layers face each other across a "
    f"{WIRE_GAP:.0f} mm wire gap); buck wired before closing the lid, ≥20 mm beside the terminal\n"
    "To measure:      tripod head body and knobs at the front end of travel (also nose-down tilt), ULN2003 height with plugs, "
    "28BYJ-48 cable exit, USB-C plug size (floor opening)."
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
    fig.suptitle("Variant 4 – 'L': proven Arca clamp + motor on top, electronics standing "
                 "vertically below the motor", fontsize=13, weight="bold")
    fig.text(0.01, 0.005, NOTES, fontsize=8.1, va="bottom", family="monospace")
    fig.tight_layout(rect=(0, 0.085, 1, 0.97))
    fig.savefig(OUT / "wariant4.png", dpi=110)
    plt.close(fig)
    print(OUT / "wariant4.png")

    print(f"IR D5 at X {D5[0]:.1f}, Y {D5[1]:.1f}, Z {D5[2]:.1f}; board tilt {IR_TILT:.0f}°")
    for k, s in SENSORS.items():
        print(f"  {k}: elevation {IR_EL[k]:.1f}° (deviation {abs(IR_EL[k] - IR_TILT):.1f}°),"
              f" azimuth {ir_azimuth(s):+.1f}°")
    print(f"Lower frame edge: Y {LID_OUT:.1f} → +{fov_low(LID_OUT):.1f} "
          f"(plate +{PLATE_T:.0f}); v8 Y {m.y_front:.0f} → {fov_low(m.y_front):+.1f}")
    print(f"Overhang {LID_OUT:.1f}; box Y {REAR_Y}…{LID_OUT:.1f}, Z {BOX_BOT:.1f}…0; "
          f"width {2 * HALF_OUT:.1f}")
    print(f"Layers Y: Arduino PCB {ARD_PCB_Y[0]:.1f}…{ARD_PCB_Y[1]:.1f}, plugs to "
          f"{ARD_RA_Y:.1f}; gap to {FACE_Y:.1f}; ULN face {ULN_FACE_RA:.1f} "
          f"(straight {ULN_FACE_STRAIGHT:.1f}); front PCB {F_PCB[0]:.1f}…{F_PCB[1]:.1f}; "
          f"lid {LID_IN:.1f}…{LID_OUT:.1f}")
    print(f"Z: Arduino {ARD_Z0:.1f}…{ARD_Z1:.1f}; ULN {ULN_Z[0]:.1f}…{ULN_Z[1]:.1f}; "
          f"buck {BUCK_Z[0]:.1f}…{BUCK_Z[1]:.1f}; ceiling {CEIL_TOP}")
    print(f"Rear wall ↔ head clamp {REAR_Y - HEAD_Y[1]:.1f}; lens axis above leg bottom "
          f"{LENS_AXIS - BOX_BOT:.1f}; motor shaft in coupler {COUP_Y[1] - SHAFT_TIP:.1f}")


if __name__ == "__main__":
    main()
