"""Szkic poglądowy wariantu 3 („siodło”) napędu na W-200 (nie CAD).

Elektronika przechodzi z obudowy przed prowadnicą (v8) do dwóch płaskich
kieszeni po bokach prowadnicy, za sprawdzonym modułem zacisku Arca + ściany
silnika. Opisy na rysunku są po angielsku (prośba użytkownika).
Wymiary wspólne z modelem biorę z `naped_model.py`.

Układ jak w modelu: Y wzdłuż prowadnicy (Y = 0 czoło, obiektyw patrzy w +Y),
X + w prawo zza aparatu, Z = 0 górna płaszczyzna jaskółki.

Uruchom z `modele_konstrukcyjne/`:
    ../../../cadquery_models/.venv/bin/python naped_przedni/szkice/szkic_wariantu3.py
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
C_POD = "#26a69a"
C_LID = "#00796b"
C_MOTOR = "#2e7d32"
C_COUP = "#c9a227"
C_TRIPOD = "#8d6e63"
C_IR = "#d62728"
C_ARD = "#1565c0"
C_ULN = "#7b1fa2"
C_BUCK = "#ad1457"
C_V8 = "#7f8c8d"

# --- prowadnica, zacisk Arca, silnik (z modelu v8) ----------------------------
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
WIREBOX_Z = MOTOR_ZC - m.motor_wirebox_reach
PLATE_END = m.wall_y1 + m.gusset_length          # płyta skrócona za wzmocnieniem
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
CAM_BASE = 23.0                                   # zmierzone 2026-12-03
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

# --- wariant 3: siodło z dwiema kieszeniami + pokrywy -------------------------
WALL = 2.4
POD_BOT = -13.0                                   # 6 mm nad zaciskiem głowicy
FLOOR_TOP = POD_BOT + 2.0
LID_TOP = 12.0                                    # 11 mm pod spodem aparatu
LID_T = 2.4
LID_UNDER = LID_TOP - LID_T
REAR_Y = CAM_CLAMP_Y[1] + 5.0                     # 5 mm od stopki aparatu
LAP_Y = (CLAMP_Y[0] - 12.0, CLAMP_Y[0])           # zakładka: tył płyty ↔ mostek
L_POD = (-79.2, -(RAIL_HALF + 0.5), REAR_Y, CLAMP_Y[0])   # x0, x1, y0, y1
R_POD = (JAW_R + 0.5, 62.0, REAR_Y, 1.0)
BRIDGE = (L_POD[1], R_POD[0], REAR_Y, CLAMP_Y[0])  # Z 0…5 na jaskółce
CHANNEL_Y = (-92.0, -78.0)                        # kanał taśmy pod mostkiem
SECTION_Y = -100.0

# Arduino w lewej kieszeni: długim bokiem wzdłuż Y, USB-C do przodu,
# listwa cyfrowa od strony prowadnicy (wewnątrz), listwa zasilania na zewnątrz.
ARD_X = (L_POD[0] + WALL + m.board_clear,
         L_POD[0] + WALL + m.board_clear + m.arduino_width)
ARD_Y1 = L_POD[3] - WALL - m.arduino_front_gap
ARD_Y0 = ARD_Y1 - m.arduino_length
ARD_PCB = (FLOOR_TOP + 3.0, FLOOR_TOP + 3.0 + m.arduino_thickness)
HDR_TOP = ARD_PCB[1] + m.arduino_header_height
JACK_TOP = ARD_PCB[1] + 11.0
RA_TOP = HDR_TOP + 3.5                            # wtyki Dupont kątowe 90°
STRAIGHT_TOP = ARD_PCB[1] + m.dupont_top + m.dupont_bend
DIG_X = ARD_X[0] + 50.8                           # oś listwy cyfrowej
PWR_X = ARD_X[0] + 2.54                           # oś listwy zasilania
DIG_Y = (ARD_Y1 - m.dupont_right_x[1], ARD_Y1 - m.dupont_right_x[0])
PWR_Y = (ARD_Y1 - m.dupont_left_x[1], ARD_Y1 - m.dupont_left_x[0])
USB_X = ARD_X[0] + m.usb_c_center_y
JACK_X = ARD_X[0] + m.jack_center_y

# Prawa kieszeń (od tyłu): przetwornica, strefa przewodów + gniazdo DC, ULN, IR.
R_IN = (R_POD[0] + WALL, R_POD[1] - WALL)
R_MID = sum(R_IN) / 2
BUCK_X = (R_MID - m.buck_width / 2, R_MID + m.buck_width / 2)
BUCK_Y = (REAR_Y + WALL + 0.6, REAR_Y + WALL + 0.6 + m.buck_length)
BUCK_PCB = (FLOOR_TOP, FLOOR_TOP + m.buck_pcb)    # na półkach, okno w dnie
BUCK_TOP = BUCK_PCB[1] + m.buck_parts
TERM_TOP = BUCK_PCB[1] + m.buck_terminal_height
TERM_Y = (BUCK_Y[1] - m.buck_terminal[1], BUCK_Y[1] - m.buck_terminal[0])
TERM_X = (BUCK_X[0] + m.buck_terminal[2], BUCK_X[0] + m.buck_terminal[3])
ULN_Y = (-73.5, -73.5 + m.uln_length)             # 35 wzdłuż Y, 32 w poprzek
ULN_X = (R_MID - m.uln_width / 2, R_MID + m.uln_width / 2)
ULN_PCB = (FLOOR_TOP, FLOOR_TOP + 1.6)
ULN_TOP_RA = ULN_PCB[1] + 15.0                    # złącza kątowe / przewody
ULN_TOP_STRAIGHT = ULN_PCB[1] + m.uln_parts
WIRE_ZONE = (BUCK_Y[1], ULN_Y[0])
DC_Y, DC_Z = -85.0, 0.0                           # gniazdo DC w zewn. ścianie

# IR: płytka w zagłębieniu prawej pokrywy, D5 na tylnej górnej krawędzi.
IR_X = 47.0
D5 = (IR_X, -28.0, LID_TOP)


def ir_elevation(sensor):
    sx, sy, sz = sensor
    return math.degrees(math.atan2(sz - D5[2], math.hypot(sx - D5[0], sy - D5[1])))


def ir_azimuth(sensor):
    sx, sy, _ = sensor
    return math.degrees(math.atan2(sx - D5[0], D5[1] - sy))


IR_EL = {k: ir_elevation(v) for k, v in SENSORS.items()}
IR_TILT = round(sum(IR_EL.values()) / len(IR_EL))
_ct, _st = math.cos(math.radians(IR_TILT)), math.sin(math.radians(IR_TILT))
IR_JST = (IR_X, D5[1] + m.pcb_length * _ct, D5[2] - m.pcb_length * _st)
IR_XS = (IR_X - m.pcb_width / 2, IR_X + m.pcb_width / 2)


def fov_low(y):
    """Dolna krawędź kadru (ob. 30 mm, ostrość daleko) na odległości y."""
    return LENS_AXIS - (y - PUPIL_Y) * math.tan(math.radians(HALF_V))


def lens_under(x, d):
    r = d / 2
    return LENS_AXIS - math.sqrt(r * r - x * x) if abs(x) < r else None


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
    label(ax, (51, fov_low(51)), f"lower frame edge ≈ +{fov_low(51):.0f} at Y 51",
          (85, 42), color="#a07800")

    # prowadnica
    rect(ax, *RAIL_Y, -DOVE, 0, fc="#bdbdbd", ec="k")
    rect(ax, *RAIL_Y, -RAIL_H, -DOVE, fc=C_RAIL, ec="k")
    rect(ax, -232, -200, AXIS_Z - 11, AXIS_Z + 11, fc="#757575", ec="k")
    ax.plot([-232, 51], [AXIS_Z] * 2, ls="--", color="k", lw=0.6)
    note(ax, -172, -9.5, "W-200 rail", fs=6.5)

    # statyw (nieruchomy)
    rect(ax, *TRIPOD_FRONT, -RAIL_H - 10, -RAIL_H, fc=C_TRIPOD, ec="k", alpha=0.8)
    rect(ax, *TRIPOD_REAR, -RAIL_H - 10, -RAIL_H, fc="none", ec=C_TRIPOD, ls=":")
    rect(ax, *HEAD_Y, HEAD_BOT, HEAD_TOP, fc="none", ec=C_TRIPOD, ls="--")
    rect(ax, -32, -12, -75, HEAD_BOT, fc="none", ec=C_TRIPOD, ls="--")
    note(ax, -22, -60, "tripod head\n(stationary)", color=C_TRIPOD)
    ax.annotate("", xy=(TRIPOD_REAR[0] + 19, -30), xytext=(TRIPOD_FRONT[0] + 19, -30),
                arrowprops=dict(arrowstyle="<->", color=C_TRIPOD, lw=0.8))
    note(ax, -110, -30, "tripod foot travel relative to the rail", color=C_TRIPOD)
    label(ax, (HEAD_Y[0], HEAD_TOP), f"head clamp top ≈ −{-HEAD_TOP:.0f} (MEASURE)",
          (-150, -50), color=C_TRIPOD)

    # aparat i obiektywy
    rect(ax, *CAM_CLAMP_Y, 0, CAM_BASE, fc="#9e9e9e", ec="k")
    rect(ax, CAM_CLAMP_Y[0], CAM_FRONT, CAM_BASE, CAM_TOP, fc=C_CAM, ec="k")
    note(ax, -177, 72, "a6000", fs=8)
    note(ax, -175, 11, "camera clamp", fs=6.5)
    for txt, d, length, ls in LENSES:
        fc = "#e0e0e0" if ls == ":" else "none"
        rect(ax, CAM_FRONT, CAM_FRONT + length, LENS_AXIS - d / 2, LENS_AXIS + d / 2,
             fc=fc, ec="#555", ls=ls, lw=1.0)
    note(ax, -125, LENS_AXIS + 4, "lens Ø62", fs=7)
    label(ax, (-60, LENS_AXIS - 39.5), "lens Ø79 × 130 (underside ≈ +16.5)", (-80, 100))
    for (name, (sx, sy, sz)), mk in zip(SENSORS.items(), ("o", "s")):
        ax.plot(sy, sz, mk, color=C_IR, ms=5, zorder=5)
    label(ax, (SENSORS["a6000"][1], SENSORS["a6000"][2]), "IR sensor a6000 (≈)",
          (-232, 95), color=C_IR)
    label(ax, (SENSORS["a7 II"][1], SENSORS["a7 II"][2]), "a7 II (≈)",
          (-232, 103), color=C_IR)

    # porównanie z v8
    rect(ax, m.y_rear, m.y_front, m.box_bottom, PLATE_T, fc="none", ec=C_V8, ls="--",
         lw=1.0)
    note(ax, 145, -50, "v8 electronics box\n(dashed, for comparison)", color=C_V8)

    # moduł Arca + ściana silnika (sprawdzony, bez zmian)
    rect(ax, CLAMP_Y[0], PLATE_END, 0, PLATE_T, fc=C_BASE, ec="k")
    rect(ax, *LAP_Y, 0, PLATE_T / 2, fc=C_BASE, ec="k", hatch="////")
    rect(ax, *CLAMP_Y, -m.jaw_depth, 0, fc=C_BASE, ec="k", alpha=0.35, ls="--")
    rect(ax, 0, m.end_stop_length, -m.end_stop_depth, 0, fc=C_BASE, ec="k")
    rect(ax, *WALL_Y, WALL_BOTTOM, PLATE_T, fc=C_BASE, ec="k")
    ax.add_patch(Polygon([(WALL_Y[1], 0), (PLATE_END, 0),
                          (WALL_Y[1], -m.gusset_depth)], closed=True, fc=C_BASE,
                         ec="k", alpha=0.6))
    rect(ax, *COUP_Y, AXIS_Z - COUP_R, AXIS_Z + COUP_R, fc=C_COUP, ec="k", alpha=0.9)
    rect(ax, *MOTOR_Y, MOTOR_ZC - MOTOR_R, MOTOR_ZC + MOTOR_R, fc=C_MOTOR, ec="k",
         alpha=0.85)
    rect(ax, 36, 47, WIREBOX_Z, MOTOR_ZC - MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.6)
    label(ax, (WALL_Y[1], -22), "proven Arca clamp + motor wall\n(v8, unchanged)",
          (55, -75), color="#b9770e")
    label(ax, (LAP_Y[0] + 3, PLATE_T / 2), "half-lap joint, 2× M3", (-118, 32))

    # prawa kieszeń (na pierwszym planie) i pokrywa
    x0, x1, y0, y1 = R_POD
    rect(ax, y0, y1, POD_BOT, LID_UNDER, fc=C_POD, ec="k", alpha=0.18, lw=1.5)
    rect(ax, y0, y1, LID_UNDER, LID_TOP, fc=C_LID, ec="k", alpha=0.85)
    rect(ax, L_POD[2], L_POD[3], POD_BOT, LID_TOP, fc="none", ec=C_LID, ls=":", lw=1.0)
    rect(ax, *BUCK_Y, BUCK_PCB[0], BUCK_TOP, fc=C_BUCK, ec="k", alpha=0.4, ls="--")
    rect(ax, *TERM_Y, BUCK_PCB[1], TERM_TOP, fc=C_BUCK, ec="k", alpha=0.8)
    note(ax, sum(BUCK_Y) / 2, -3, "buck", fs=6.5, color=C_BUCK)
    rect(ax, *WIRE_ZONE, FLOOR_TOP, LID_UNDER, fc="none", ec="#555", hatch="..", lw=0.4)
    ax.add_patch(Circle((DC_Y, DC_Z), m.dc_panel_hole / 2, fc="w", ec="k", lw=1.0))
    rect(ax, *ULN_Y, ULN_PCB[0], ULN_TOP_RA, fc=C_ULN, ec="k", alpha=0.45, ls="--")
    rect(ax, *ULN_Y, ULN_TOP_RA, ULN_TOP_STRAIGHT, fc="none", ec=C_IR, ls=":", lw=0.9)
    note(ax, sum(ULN_Y) / 2, -3, "ULN2003", fs=6.5, color=C_ULN)
    ax.plot([IR_JST[1], D5[1]], [IR_JST[2], D5[2]], color=C_IR, lw=3.5,
            solid_capstyle="butt")
    for _, (sx, sy, sz) in SENSORS.items():
        beam(ax, (D5[1], D5[2]), (sy, sz))
    note(ax, -60, 58, f"IR beam {min(IR_EL.values()):.0f}°…{max(IR_EL.values()):.0f}°\n"
         f"(board tilt {IR_TILT}°, X ≈ 45…52)", color=C_IR)
    label(ax, (DC_Y, DC_Z), "DC jack (side wall)", (-122, -22))
    label(ax, (sum(WIRE_ZONE) / 2, LID_UNDER - 1), "wire zone ≥ 20",
          (-98, 22), fs=7)

    # wymiary i poziomy
    ax.axhline(0, color="#bbb", lw=0.5, zorder=-1)
    for z in (CAM_BASE, LID_TOP):
        ax.plot([-150, 60], [z, z], ls=":", color="#555", lw=0.8)
    note(ax, 30, CAM_BASE + 2.5, f"camera base +{CAM_BASE:.0f} (measured)", fs=6.5)
    note(ax, 50, LID_TOP + 2.5, f"lid top +{LID_TOP:.0f}", fs=6.5)
    dim(ax, (0, -50), (PLATE_END + 5, -50), "≈51 forward\n(v8: ≈110)", off=(0, -8))
    dim(ax, (R_POD[2] - 3, POD_BOT), (R_POD[2] - 3, LID_TOP), "25", off=(-5, 0))
    dim(ax, (R_POD[3] + 6, LID_TOP), (R_POD[3] + 6, CAM_BASE), "11", off=(5, 0), fs=7)

    ax.set_xlim(-240, 195)
    ax.set_ylim(-80, 108)
    ax.set_aspect("equal")
    ax.set_xlabel("Y [mm]  (→ towards the lens / subject)")
    ax.set_ylabel("Z [mm]  (0 = top of the dovetail)")
    ax.grid(alpha=0.2)


# --- widok z góry (Y–X), +X w dół -----------------------------------------------
def top(ax):
    rect(ax, *RAIL_Y, -RAIL_HALF, RAIL_HALF, fc="#bdbdbd", ec="k")
    rect(ax, -232, -200, -12, 12, fc="#757575", ec="k")
    ax.plot([-232, PLATE_END + 5], [0, 0], ls="--", color="k", lw=0.6)

    # aparat (nad prowadnicą — tylko obrysy)
    rect(ax, *CAM_CLAMP_Y, -CAM_CLAMP_HALF, CAM_CLAMP_HALF, fc="#9e9e9e", ec="k")
    rect(ax, CAM_CLAMP_Y[0], CAM_FRONT, -CAM_HALF, CAM_HALF, fc="none", ec="#777",
         ls="--", lw=1.0)
    for _, d, length, ls in LENSES:
        rect(ax, CAM_FRONT, CAM_FRONT + length, -d / 2, d / 2, fc="none", ec="#777",
             ls=ls, lw=0.9)
    note(ax, -177, -45, "camera body\n(above)", fs=6.5, color="#555")
    label(ax, (-12, -39.5), "lens Ø79 (above)", (12, -68), fs=6.5, color="#555")
    for (sx, sy, _), mk in zip(SENSORS.values(), ("o", "s")):
        ax.plot(sy, sx, mk, color=C_IR, ms=5, zorder=5)

    # statyw
    rect(ax, *TRIPOD_FRONT, -RAIL_HALF, RAIL_HALF, fc="none", ec=C_TRIPOD, ls="--", lw=1.2)
    rect(ax, *HEAD_Y, -HEAD_HALF, HEAD_HALF, fc="none", ec=C_TRIPOD, ls=":")

    # moduł Arca + silnik
    rect(ax, *CLAMP_Y, JAW_L, JAW_R, fc=C_BASE, ec="k", alpha=0.9)
    rect(ax, 0, PLATE_END, -WALL_HALF, WALL_HALF, fc=C_BASE, ec="k", alpha=0.9)
    rect(ax, *LAP_Y, -RAIL_HALF, RAIL_HALF, fc=C_BASE, ec="k", hatch="////")
    rect(ax, *COUP_Y, -COUP_R, COUP_R, fc=C_COUP, ec="k")
    rect(ax, *WALL_Y, -WALL_HALF, WALL_HALF, fc=C_BASE, ec="k")
    rect(ax, *MOTOR_Y, -MOTOR_R, MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.85)
    note(ax, -30, 0, "Arca clamp", fs=7)
    rect(ax, CLAMP_Y[0], 0, JAW_L - 32, JAW_L, fc="none", ec="#b9770e", hatch="\\\\",
         lw=0.5)
    ax.plot(m.lock_screw_y, JAW_L, "o", color="k", ms=4)
    note(ax, -30, JAW_L - 18, "keep free:\nM4 lock screw access", fs=6.5, color="#b9770e")

    # siodło: mostek + kieszenie
    rect(ax, BRIDGE[2], BRIDGE[3], BRIDGE[0], BRIDGE[1], fc=C_POD, ec="k", alpha=0.3)
    rect(ax, *CHANNEL_Y, BRIDGE[0] - WALL, BRIDGE[1] + WALL, fc="none", ec="k", ls="--",
         lw=0.8)
    note(ax, -103, 2.5, "deck on the rail\n(Z 0…5)", fs=6.5)
    label(ax, (CHANNEL_Y[1], 10), "ribbon channel\nunder the deck", (-40, 52), fs=6.5)
    for x0, x1, y0, y1 in (L_POD, R_POD):
        rect(ax, y0, y1, x0, x1, fc=C_POD, ec="k", alpha=0.18, lw=1.5)
        rect(ax, y0 + WALL, y1 - WALL, x0 + WALL, x1 - WALL, fc="none", ec=C_LID, lw=0.6)

    # Arduino
    rect(ax, ARD_Y0, ARD_Y1, *ARD_X, fc=C_ARD, ec="k", alpha=0.45)
    rect(ax, *DIG_Y, DIG_X - 1.3, DIG_X + 1.3, fc="k", ec="k")
    rect(ax, *PWR_Y, PWR_X - 1.3, PWR_X + 1.3, fc="k", ec="k")
    for y in (DIG_Y[0] + 6, DIG_Y[0] + 18):
        ax.annotate("", xy=(y, DIG_X - 14), xytext=(y, DIG_X),
                    arrowprops=dict(arrowstyle="->", color="k", lw=0.8))
    rect(ax, ARD_Y1 - 7, ARD_Y1 + 1.5, USB_X - 4.5, USB_X + 4.5, fc="#555", ec="k")
    rect(ax, ARD_Y1 - 12, ARD_Y1 + 2, JACK_X - 4.5, JACK_X + 4.5, fc="#333", ec="k")
    note(ax, sum((ARD_Y0, ARD_Y1)) / 2, -55, "Arduino UNO R4\n(flat, 68.6 × 53.3)",
         fs=7, color=C_ARD)
    label(ax, (ARD_Y1, USB_X), "USB-C → front", (-40, -76), fs=6.5)
    label(ax, (DIG_Y[0] + 12, DIG_X - 10), "90° Dupont plugs", (-200, -72), fs=6.5)

    # prawa kieszeń
    rect(ax, *BUCK_Y, *BUCK_X, fc=C_BUCK, ec="k", alpha=0.45)
    rect(ax, *TERM_Y, *TERM_X, fc=C_BUCK, ec="k", alpha=0.9)
    note(ax, sum(BUCK_Y) / 2 - 6, R_MID, "buck", fs=7, color=C_BUCK)
    rect(ax, *WIRE_ZONE, *R_IN, fc="none", ec="#555", hatch="..", lw=0.4)
    rect(ax, DC_Y - 6.5, DC_Y + 6.5, R_POD[1], R_POD[1] + 4, fc="#333", ec="k")
    rect(ax, DC_Y - 4, DC_Y + 4, R_POD[1] - WALL - m.dc_panel_depth, R_POD[1] - WALL,
         fc="none", ec="#333", ls="--", lw=0.8)
    rect(ax, *ULN_Y, *ULN_X, fc=C_ULN, ec="k", alpha=0.45)
    note(ax, sum(ULN_Y) / 2, R_MID, "ULN2003", fs=7, color=C_ULN)
    rect(ax, D5[1], IR_JST[1], *IR_XS, fc=C_IR, ec="k", alpha=0.75)
    for sx, sy, _ in SENSORS.values():
        beam(ax, (D5[1], D5[0]), (sy, sx))
    label(ax, (sum(WIRE_ZONE) / 2, R_IN[0] + 3), "terminal → wire zone ≥ 20",
          (-200, 75), fs=6.5)
    label(ax, (DC_Y, R_POD[1] + 4), "DC jack", (-75, 84), fs=6.5)
    label(ax, ((D5[1] + IR_JST[1]) / 2, IR_XS[1]), "IR board (tilted, in lid)",
          (5, 76), fs=6.5, color=C_IR)
    ax.plot([MOTOR_Y[0] + 6, 10, R_POD[3]], [MOTOR_R, 30, 40], ls=":", color=C_MOTOR,
            lw=1.2)
    label(ax, (12, 30), "motor cable", (40, 55), fs=6.5, color=C_MOTOR)

    # wymiary
    dim(ax, (PLATE_END + 15, L_POD[0]), (PLATE_END + 15, R_POD[1]),
        f"≈{R_POD[1] - L_POD[0]:.0f}", off=(9, 0))
    dim(ax, (R_POD[2], R_POD[1] + 9), (R_POD[3], R_POD[1] + 9),
        f"{R_POD[3] - R_POD[2]:.0f}", off=(0, 0), fs=7)
    dim(ax, (L_POD[2], L_POD[0] - 5), (L_POD[3], L_POD[0] - 5),
        f"{L_POD[3] - L_POD[2]:.0f}", off=(18, 0), fs=7)
    ax.plot([SECTION_Y] * 2, [-90, 90], ls="-.", color="k", lw=0.8)
    for x in (-89, 89):
        note(ax, SECTION_Y - 8, x, "A", fs=7)

    ax.set_xlim(-235, 80)
    ax.set_ylim(-95, 95)
    ax.invert_yaxis()
    ax.set_aspect("equal")
    ax.set_xlabel("Y [mm]")
    ax.set_ylabel("X [mm]  (+ = right side seen from behind the camera)")
    ax.grid(alpha=0.2)


# --- przekrój A–A (X–Z) przy Y = −100, patrząc zza aparatu w stronę obiektu -----
def u_pod(ax, x0, x1, window=None):
    """Kieszeń w przekroju: ściany + dno (opcjonalnie okno w dnie)."""
    pts = [(x0, LID_UNDER), (x0, POD_BOT), (x1, POD_BOT), (x1, LID_UNDER),
           (x1 - WALL, LID_UNDER), (x1 - WALL, FLOOR_TOP), (x0 + WALL, FLOOR_TOP),
           (x0 + WALL, LID_UNDER)]
    ax.add_patch(Polygon(pts, closed=True, fc=C_POD, ec="k", alpha=0.55))
    if window:
        rect(ax, *window, POD_BOT - 0.01, FLOOR_TOP + 0.01, fc="w", ec="k", lw=0.6)
    rect(ax, x0, x1, LID_UNDER, LID_TOP, fc=C_LID, ec="k", alpha=0.85)


def section(ax):
    # obiektywy i aparat (za płaszczyzną przekroju)
    for txt, d, _, ls in LENSES:
        ax.add_patch(Circle((0, LENS_AXIS), d / 2, fc="none", ec="#666", ls=ls, lw=1.0))
    ax.plot(0, LENS_AXIS, "+", color="#666", ms=8)
    note(ax, 0, LENS_AXIS + 2, "lens axis ≈ +56", fs=6.5, color="#555")
    note(ax, 0, 89, "Ø79 / Ø62 lens", fs=6.5, color="#555")
    ax.plot([-90, 75], [CAM_BASE] * 2, ls=":", color="#555", lw=0.8)
    note(ax, -62, CAM_BASE + 2.5, f"camera base +{CAM_BASE:.0f} (measured)", fs=6.5)
    for (sx, _, sz), mk in zip(SENSORS.values(), ("o", "s")):
        ax.plot(sx, sz, mk, color=C_IR, ms=5)
        beam(ax, (D5[0], D5[2]), (sx, sz))

    # prowadnica, statyw
    lz = -m.rail_land_height
    ax.add_patch(Polygon([(-RAIL_HALF, 0), (RAIL_HALF, 0), (RAIL_HALF, lz),
                          (RAIL_HALF - m.rail_bevel, -DOVE), (RAIL_HALF, -DOVE),
                          (RAIL_HALF, -RAIL_H), (-RAIL_HALF, -RAIL_H), (-RAIL_HALF, -DOVE),
                          (-RAIL_HALF + m.rail_bevel, -DOVE), (-RAIL_HALF, lz)],
                         closed=True, fc=C_RAIL, ec="k"))
    ax.plot(0, AXIS_Z, "k+", ms=8)
    rect(ax, -RAIL_HALF, RAIL_HALF, -RAIL_H - 10, -RAIL_H, fc="none", ec=C_TRIPOD, ls="--")
    rect(ax, -HEAD_HALF, HEAD_HALF, HEAD_BOT, HEAD_TOP, fc="none", ec=C_TRIPOD, ls="--")
    note(ax, 0, HEAD_TOP - 13, "tripod head clamp\n(when below)", fs=6.5, color=C_TRIPOD)
    dim(ax, (-HEAD_HALF - 6, HEAD_TOP), (-HEAD_HALF - 6, POD_BOT), "6", off=(-4, 0), fs=7)

    # mostek z kanałem
    rect(ax, BRIDGE[0], BRIDGE[1], 0, PLATE_T, fc=C_POD, ec="k", alpha=0.55)
    rect(ax, -7, 7, 0, 2.5, fc="none", ec="k", ls="--", lw=0.7)

    # lewa kieszeń: Arduino
    u_pod(ax, L_POD[0], L_POD[1])
    for hx in (PWR_X, DIG_X):
        rect(ax, hx - 3.5, hx + 3.5, FLOOR_TOP, ARD_PCB[0], fc=C_POD, ec="k", alpha=0.8)
    rect(ax, *ARD_X, *ARD_PCB, fc=C_ARD, ec="k")
    for hx in (PWR_X, DIG_X):
        rect(ax, hx - 1.3, hx + 1.3, ARD_PCB[1], HDR_TOP, fc="k", ec="k")
    rect(ax, DIG_X - 18, DIG_X + 1.3, HDR_TOP, RA_TOP, fc="#5d6d7e", ec="k")
    rect(ax, DIG_X - 1.3, DIG_X + 1.3, HDR_TOP, STRAIGHT_TOP, fc="none", ec=C_IR, ls="--")
    rect(ax, JACK_X - 4.5, JACK_X + 4.5, ARD_PCB[1], JACK_TOP, fc="none", ec="#333",
         ls="--", lw=0.8)

    # prawa kieszeń: przetwornica (w przekroju), ULN i IR (dalej, przerywane)
    u_pod(ax, R_POD[0], R_POD[1], window=(BUCK_X[0] + 4, BUCK_X[1] - 4))
    rect(ax, *BUCK_X, *BUCK_PCB, fc=C_BUCK, ec="k")
    rect(ax, BUCK_X[0] + 2, BUCK_X[1] - 2, BUCK_PCB[1], BUCK_TOP, fc=C_BUCK, ec="k",
         alpha=0.3)
    rect(ax, *ULN_X, ULN_PCB[1], ULN_TOP_RA, fc="none", ec=C_ULN, ls="--", lw=0.9)
    rect(ax, *ULN_X, ULN_TOP_RA, ULN_TOP_STRAIGHT, fc="none", ec=C_IR, ls=":", lw=0.9)
    ax.plot(IR_XS, [D5[2] - 0.6] * 2, color=C_IR, lw=3)
    rect(ax, *IR_XS, IR_JST[2], D5[2], fc="none", ec=C_IR, ls="--", lw=0.8)
    ax.plot([R_POD[1], R_POD[1] + 4], [DC_Z] * 2, color="#333", lw=6)

    # opisy
    label(ax, (sum(ARD_X) / 2, ARD_PCB[1]), "Arduino on 3 mm posts", (-88, -30), fs=6.5,
          color=C_ARD)
    label(ax, (DIG_X - 10, RA_TOP), f"90° Dupont, top ≈ +{RA_TOP:.1f}", (-88, 17), fs=6.5)
    label(ax, (DIG_X, STRAIGHT_TOP), f"straight Dupont +{STRAIGHT_TOP:.0f} ✗",
          (-44, 35), fs=6.5, color=C_IR, ha="right")
    label(ax, (JACK_X, JACK_TOP), f"DC jack +{JACK_TOP:.1f}", (-88, 12.5), fs=6, color="#333")
    label(ax, (BUCK_X[1] - 4, BUCK_TOP), f"buck parts +{BUCK_TOP:.1f}", (33, -24), fs=6.5,
          color=C_BUCK)
    label(ax, (BUCK_X[0] + 8, POD_BOT), "floor window\n(THT leads)", (40, -40), fs=6)
    label(ax, (ULN_X[1], ULN_TOP_STRAIGHT), f"ULN straight +{ULN_TOP_STRAIGHT:.1f} ✗",
          (40, 34), fs=6.5, color=C_IR)
    label(ax, (IR_XS[0], D5[2]), "IR board (behind)", (12, 44), fs=6.5, color=C_IR)
    label(ax, (-6, 2.5), "deck Z 0…5 + ribbon channel", (-44, 46), fs=6.5, ha="right")

    # wymiary
    x_c = R_POD[0]
    lu = lens_under(x_c, LENSES[1][1])
    dim(ax, (x_c, LID_TOP), (x_c, lu), f"{lu - LID_TOP:.1f}", off=(-5, 0), fs=7)
    lu0 = lens_under(0, LENSES[1][1])
    dim(ax, (4, PLATE_T), (4, lu0), f"{lu0 - PLATE_T:.1f}", off=(5, 0), fs=7)
    dim(ax, (L_POD[0], -50), (R_POD[1], -50), f"≈{R_POD[1] - L_POD[0]:.0f}", off=(-55, 0))
    dim(ax, (R_POD[1] + 7, POD_BOT), (R_POD[1] + 7, LID_TOP), "25", off=(4, 0), fs=7)

    ax.set_xlim(-92, 78)
    ax.set_ylim(-55, 102)
    ax.set_aspect("equal")
    ax.set_xlabel("X [mm]")
    ax.set_ylabel("Z [mm]")
    ax.grid(alpha=0.2)


NOTES = (
    "Variant 3 ('saddle')  + forward overhang ≈51 mm (motor only) instead of ≈110 mm (v8 box); nothing above +12 (camera base +23, Ø79 lens underside ≈+16.5)\n"
    "                      + proven Arca clamp + motor wall reused unchanged; boards accessible from the top (lids); IR on the right lid, beam at X ≈ 45…52 beside the lens\n"
    "                      − width ≈141 mm (a7 II body 127 mm); left/right mass asymmetry; 4 printed parts instead of 2 (clamp module, saddle with a 44 mm bridge, 2 flat lids)\n"
    "Requirements:         90° Dupont plugs on the Arduino (straight ones reach +20); ULN2003 with a 90° header or soldered wires (straight Dupont +10.6 > lid +9.6)\n"
    "                      — or a local lid bump up to +14 over the ULN (still ≥ 10 mm below the lens). Buck: ≥ 20 mm free in front of the screw terminal.\n"
    "To measure:           lens axis height and lens diameters, tripod head clamp top and knob (pods bottom −13), ULN2003 height with plugs, camera clamp length (pods end at Y −145)."
)


def main():
    fig = plt.figure(figsize=(17, 12.5))
    gs = GridSpec(2, 2, figure=fig, height_ratios=[1.05, 1], width_ratios=[1.6, 1])
    ax_s = fig.add_subplot(gs[0, :])
    ax_t = fig.add_subplot(gs[1, 0])
    ax_f = fig.add_subplot(gs[1, 1])
    side(ax_s)
    ax_s.set_title("Side view (from +X)", fontsize=10)
    top(ax_t)
    ax_t.set_title("Top view (camera shown as outlines)", fontsize=10)
    section(ax_f)
    ax_f.set_title(f"Section A–A at Y = −{-SECTION_Y:.0f},\nlooking from behind the camera",
                   fontsize=10)
    fig.suptitle("Variant 3 – flat 'saddle': electronics in low side pods beside the rail, "
                 "Arca clamp + motor module unchanged", fontsize=13, weight="bold")
    fig.text(0.01, 0.005, NOTES, fontsize=8.3, va="bottom", family="monospace")
    fig.tight_layout(rect=(0, 0.075, 1, 0.97))
    fig.savefig(OUT / "wariant3.png", dpi=110)
    plt.close(fig)
    print(OUT / "wariant3.png")

    print(f"IR D5 at X {D5[0]:.0f}, Y {D5[1]:.0f}, Z {D5[2]:.0f}; board tilt {IR_TILT}°")
    for k, s in SENSORS.items():
        print(f"  {k}: elevation {IR_EL[k]:.1f}° (deviation {abs(IR_EL[k] - IR_TILT):.1f}°),"
              f" azimuth {ir_azimuth(s):+.1f}°")
    print(f"Lower frame edge: Y 0 → +{fov_low(0):.1f}, Y 51 → +{fov_low(51):.1f}")
    for d in (62.0, 79.0):
        print(f"Lens Ø{d:.0f} underside: X 0 → +{lens_under(0, d):.1f}, "
              f"X {R_POD[0]} → +{lens_under(R_POD[0], d):.1f}")
    print(f"Width {R_POD[1] - L_POD[0]:.1f}; pods L {L_POD[3] - L_POD[2]:.0f} / "
          f"R {R_POD[3] - R_POD[2]:.0f}; wire zone {WIRE_ZONE[1] - WIRE_ZONE[0]:.1f}")
    print(f"Motor shaft in coupler: {COUP_Y[1] - SHAFT_TIP:.1f} mm")


if __name__ == "__main__":
    main()
