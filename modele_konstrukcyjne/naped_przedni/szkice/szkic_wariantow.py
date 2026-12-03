"""Szkic poglądowy dwóch wariantów rozmieszczenia napędu na W-200 (nie CAD).

Układ: Y wzdłuż prowadnicy, Y = 0 przedni koniec szyny (strona obiektywu),
Z = 0 górna płaszczyzna jaskółki (do niej przylega nasza płyta),
X: + w prawo patrząc zza aparatu.

Szkic z etapu wyboru wariantu (wybrany wariant 1). Rzeczywisty układ v8
pokazują przekroje modelu: `widoki_v8.py` → `widoki_v8.png`.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.patches import Circle, Polygon, Rectangle

OUT = Path(__file__).resolve().parent
OUT.mkdir(exist_ok=True)

C_RAIL = "#9e9e9e"
C_CAM = "#d0d0d0"
C_BASE = "#f39c12"
C_BOX = "#3498db"
C_MOTOR = "#2e7d32"
C_COUP = "#c9a227"
C_TRIPOD = "#8d6e63"
C_IR = "#d62728"

# --- wspólna geometria -------------------------------------------------------
RAIL_Y = (-200, 0)
DOVE = 4.9
RAIL_H = 14.0
AXIS_Z = -9.0
PLATE_T = 5.0
CLAMP_Y = (-60, 0)
CAM_CLAMP = (-200, -150, 0, 24)
CAM_BODY = (-200, -155, 24, 91)
LENS = (-155, -75)
LENS_AXIS_Z = 56
LENS_R = 30
SENSOR = (45, -152, 66)          # x, y, z czujnika IR a6000 (szacunek)
SENSOR_A7 = (52, -142, 97)       # x, y, z czujnika IR a7 II (szacunek)
TRIPOD_FRONT = (-41.5, -3.5)     # płytka statywowa w skrajnym przednim położeniu
TRIPOD_REAR = (-196.5, -158.5)
WALL_Y = (28, 32)
MOTOR_Y = (32, 51)
MOTOR_ZC = -17
MOTOR_R = 14


def rect(ax, x0, x1, y0, y1, **kw):
    kw.setdefault("lw", 1.2)
    ax.add_patch(Rectangle((min(x0, x1), min(y0, y1)), abs(x1 - x0), abs(y1 - y0), **kw))


def dim(ax, p1, p2, text, off=(0, 0), color="k", fs=8):
    ax.annotate("", xy=p1, xytext=p2,
                arrowprops=dict(arrowstyle="<->", color=color, lw=0.9))
    mx, my = (p1[0] + p2[0]) / 2 + off[0], (p1[1] + p2[1]) / 2 + off[1]
    ax.text(mx, my, text, ha="center", va="center", fontsize=fs, color=color,
            bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.85))


def label(ax, xy, txt, xytext, fs=7.5, color="k"):
    ax.annotate(txt, xy=xy, xytext=xytext, fontsize=fs, color=color,
                arrowprops=dict(arrowstyle="-", color=color, lw=0.6),
                bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.8))


# --- widok z boku (Y–Z) -------------------------------------------------------
def side_common(ax):
    # pole widzenia — przykład: ~30 mm na APS-C, pion ±14,5°, ostrość daleko
    import math
    t = math.tan(math.radians(14.5))
    y_end = 195
    d = y_end - LENS[1]
    ax.add_patch(Polygon([(LENS[1], LENS_AXIS_Z), (y_end, LENS_AXIS_Z + d * t),
                          (y_end, LENS_AXIS_Z - d * t)],
                         closed=True, fc="#fff59d", ec="#fbc02d", lw=0.6, alpha=0.35, zorder=0))
    ax.text(150, 92, "przykładowe pole widzenia (pion)\nob. ~30 mm, ostrość daleko",
            fontsize=7, color="#a07800", ha="center")
    ax.plot([LENS[1], y_end], [LENS_AXIS_Z] * 2, ls="-.", color="#a07800", lw=0.7)

    # szyna
    rect(ax, *RAIL_Y, -DOVE, 0, fc="#bdbdbd", ec="k")
    rect(ax, *RAIL_Y, -RAIL_H, -DOVE, fc=C_RAIL, ec="k")
    ax.plot([-232, 12], [AXIS_Z] * 2, ls="--", color="k", lw=0.7)
    rect(ax, -232, -200, AXIS_Z - 11, AXIS_Z + 11, fc="#757575", ec="k")      # tylna korbka
    rect(ax, 0, 30, AXIS_Z - 11, AXIS_Z + 11, fc="none", ec="#757575", ls=":")  # zdjęta korbka
    label(ax, (15, AXIS_Z + 11), "przednia korbka\nzdjęta", (5, 24))
    ax.text(-110, -11.5, "W-200: jaskółka 4,9 + korpus 9,1 (oś śruby Z = −9)",
            fontsize=7, ha="center", va="center")

    # płytka statywowa + głowica (stałe, szyna się przesuwa)
    rect(ax, *TRIPOD_FRONT, -24, -RAIL_H, fc=C_TRIPOD, ec="k", alpha=0.8)
    rect(ax, *TRIPOD_REAR, -24, -RAIL_H, fc="none", ec=C_TRIPOD, ls=":")
    rect(ax, -50, 6, -40, -24, fc="none", ec=C_TRIPOD, ls="--")
    rect(ax, -32, -12, -75, -40, fc="none", ec=C_TRIPOD, ls="--")
    ax.text(-22, -58, "głowica\nstatywu\n(stała)", fontsize=7, ha="center", color=C_TRIPOD)
    ax.annotate("", xy=(TRIPOD_REAR[0] + 19, -30), xytext=(TRIPOD_FRONT[0] + 19, -30),
                arrowprops=dict(arrowstyle="<->", color=C_TRIPOD, lw=0.8))
    ax.text(-100, -35, "położenie płytki statywowej względem szyny: przód ↔ tył (skok)",
            fontsize=7, ha="center", color=C_TRIPOD)

    # aparat
    rect(ax, *CAM_CLAMP[:2], *CAM_CLAMP[2:], fc="#9e9e9e", ec="k")
    rect(ax, *CAM_BODY[:2], *CAM_BODY[2:], fc=C_CAM, ec="k")
    rect(ax, *LENS, LENS_AXIS_Z - LENS_R, LENS_AXIS_Z + LENS_R, fc="#e0e0e0", ec="k")
    ax.text(-177, 57, "a6000", ha="center", fontsize=8)
    ax.text(-115, 56, "obiektyw", ha="center", fontsize=8)
    ax.plot(SENSOR[1], SENSOR[2], "o", color=C_IR, ms=5)
    label(ax, (SENSOR[1], SENSOR[2]), "czujnik IR\na6000 (≈)", (-150, 96), color=C_IR)
    ax.plot(SENSOR_A7[1], SENSOR_A7[2], "s", color=C_IR, ms=5)
    label(ax, (SENSOR_A7[1], SENSOR_A7[2]), "a7 II (≈)", (-110, 100), color=C_IR)

    # wspólna część bazy: płyta na jaskółce
    rect(ax, CLAMP_Y[0], 0, 0, PLATE_T, fc=C_BASE, ec="k")
    rect(ax, CLAMP_Y[0], 0, -4.5, 0, fc=C_BASE, ec="none", alpha=0.35)
    label(ax, (-30, PLATE_T), "nasza płyta (5 mm) na jaskółce", (-80, 16))

    # sprzęgło, ściana silnika, silnik
    rect(ax, 0, 25, AXIS_Z - 9.5, AXIS_Z + 9.5, fc=C_COUP, ec="k", alpha=0.9)
    rect(ax, *WALL_Y, -26, PLATE_T, fc=C_BASE, ec="k")
    rect(ax, *MOTOR_Y, MOTOR_ZC - MOTOR_R, MOTOR_ZC + MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.85)
    rect(ax, 36, 47, -34.5, MOTOR_ZC - MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.6)
    ax.plot([0, 51], [AXIS_Z] * 2, ls="--", color="k", lw=0.7)

    ax.axhline(0, color="#bbb", lw=0.5, zorder=-1)
    ax.set_xlim(-240, 195)
    ax.set_ylim(-80, 105)
    ax.set_aspect("equal")
    ax.set_xlabel("Y [mm]  (→ kierunek obiektywu / obiektu)")
    ax.set_ylabel("Z [mm]  (0 = góra jaskółki)")
    ax.grid(alpha=0.2)


def beam(ax, p_ir, p_sensor, **kw):
    ax.annotate("", xy=p_sensor, xytext=p_ir,
                arrowprops=dict(arrowstyle="->", color=C_IR, lw=1.1, ls="--", **kw))


# --- widok z góry (Y–X) -------------------------------------------------------
def top_common(ax):
    rect(ax, *RAIL_Y, -19, 19, fc="#bdbdbd", ec="k")
    rect(ax, -232, -200, -12, 12, fc="#757575", ec="k")
    rect(ax, *TRIPOD_FRONT, -19, 19, fc="none", ec=C_TRIPOD, ls="--", lw=1.4)
    rect(ax, -50, 6, -30, 30, fc="none", ec=C_TRIPOD, ls=":")
    ax.text(-22, -38, "płytka / zacisk statywu\n(pod szyną, przód skoku)", fontsize=6.5,
            ha="center", va="top", color=C_TRIPOD)
    rect(ax, *CAM_BODY[:2], -60, 60, fc=C_CAM, ec="k", alpha=0.7)
    rect(ax, *LENS, -LENS_R, LENS_R, fc="#e0e0e0", ec="k", alpha=0.7)
    ax.plot(SENSOR[1], SENSOR[0], "o", color=C_IR, ms=5)
    ax.plot(SENSOR_A7[1], SENSOR_A7[0], "s", color=C_IR, ms=5)
    rect(ax, CLAMP_Y[0], 0, -26, 26, fc=C_BASE, ec="k", alpha=0.9)
    rect(ax, 0, 25, -9.5, 9.5, fc=C_COUP, ec="k")
    rect(ax, *WALL_Y, -25, 25, fc=C_BASE, ec="k")
    rect(ax, *MOTOR_Y, -14, 14, fc=C_MOTOR, ec="k", alpha=0.85)
    ax.plot([-232, 51], [0, 0], ls="--", color="k", lw=0.6)
    ax.set_xlim(-240, 195)
    ax.set_ylim(-70, 70)
    ax.invert_yaxis()            # widok z góry: +X (prawa zza aparatu) w dół
    ax.set_aspect("equal")
    ax.set_xlabel("Y [mm]")
    ax.set_ylabel("X [mm]  (+ = prawa strona zza aparatu)")
    ax.grid(alpha=0.2)


# --- przekrój poprzeczny (X–Z), patrząc zza aparatu w stronę obiektu ----------
def front_common(ax):
    rect(ax, -60, 60, *CAM_BODY[2:], fc="none", ec="#999", ls=":")
    ax.add_patch(Circle((0, LENS_AXIS_Z), LENS_R, fc="none", ec="#999", ls=":"))
    ax.text(0, 93, "aparat / obiektyw (z tyłu)", fontsize=7, ha="center", color="#777")
    ax.plot(SENSOR[0], SENSOR[2], "o", color=C_IR, ms=5)
    ax.plot(SENSOR_A7[0], SENSOR_A7[2], "s", color=C_IR, ms=5)
    # profil szyny
    ax.add_patch(Polygon([(-19, 0), (19, 0), (19, -1.9), (16, -DOVE), (19, -DOVE), (19, -RAIL_H),
                          (-19, -RAIL_H), (-19, -DOVE), (-16, -DOVE), (-19, -1.9)],
                         closed=True, fc=C_RAIL, ec="k"))
    ax.plot(0, AXIS_Z, "k+", ms=8)
    # płytka statywowa + zacisk głowicy
    rect(ax, -19, 19, -24, -RAIL_H, fc=C_TRIPOD, ec="k", alpha=0.8)
    rect(ax, -30, 30, -40, -24, fc="none", ec=C_TRIPOD, ls="--")
    rect(ax, 30, 48, -36, -28, fc="none", ec=C_TRIPOD, ls="--")
    ax.text(39, -44, "pokrętło\nzacisku?", fontsize=6.5, ha="center", color=C_TRIPOD)
    # nasza płyta + szczęki z wargami w podcięciu
    for s in (-1, 1):
        ax.add_patch(Polygon([(s * 19.4, 0), (s * 24, 0), (s * 24, -4.5), (s * 16.6, -4.5),
                              (s * 16.6, -3.6), (s * 19.4, -1.9)],
                             closed=True, fc=C_BASE, ec="k"))
    rect(ax, -26, 26, 0, PLATE_T, fc=C_BASE, ec="k")
    ax.set_xlim(-75, 75)
    ax.set_ylim(-80, 105)
    ax.set_aspect("equal")
    ax.set_xlabel("X [mm]")
    ax.set_ylabel("Z [mm]")
    ax.grid(alpha=0.2)


def figure(title, side_fn, top_fn, front_fn, notes, fname):
    fig = plt.figure(figsize=(17, 11.5))
    gs = GridSpec(2, 2, figure=fig, height_ratios=[1.15, 1], width_ratios=[2.2, 1])
    ax_s = fig.add_subplot(gs[0, :])
    ax_t = fig.add_subplot(gs[1, 0])
    ax_f = fig.add_subplot(gs[1, 1])
    side_common(ax_s)
    side_fn(ax_s)
    ax_s.set_title("Widok z boku (od strony +X)", fontsize=10)
    top_common(ax_t)
    top_fn(ax_t)
    ax_t.set_title("Widok z góry (bez aparatu nad szyną)", fontsize=10)
    front_common(ax_f)
    front_fn(ax_f)
    ax_f.set_title("Przekrój przy końcu szyny (Y ≈ +5),\npatrząc zza aparatu", fontsize=10)
    fig.suptitle(title, fontsize=13, weight="bold")
    fig.text(0.01, 0.005, notes, fontsize=8.5, va="bottom", family="monospace")
    fig.tight_layout(rect=(0, 0.06, 1, 0.97))
    fig.savefig(OUT / fname, dpi=110)
    plt.close(fig)
    print(OUT / fname)


# ============================================================================
# Wariant 1: kompaktowa obudowa tuż za końcem szyny, silnik i IR w środku
# ============================================================================
V1 = dict(y0=0, y1=100, z_top=PLATE_T, z_bot=-63, step_y=15, step_z=-20, x=34)


def v1_side(ax):
    v = V1
    ax.add_patch(Polygon([(v["y0"], v["z_top"]), (v["y1"], v["z_top"]), (v["y1"], v["z_bot"]),
                          (v["step_y"], v["z_bot"]), (v["step_y"], v["step_z"]),
                          (v["y0"], v["step_z"])],
                         closed=True, fc=C_BOX, ec="k", alpha=0.25, lw=1.5, zorder=0.5))
    rect(ax, 20, 89, -60, -47, fc="#1565c0", ec="k", alpha=0.5)
    ax.text(54.5, -53.5, "UNO R4 (płasko)", fontsize=7, ha="center", va="center", color="w")
    rect(ax, 56, 96, -12, -4, fc="#7b1fa2", ec="k", alpha=0.5)
    ax.text(76, -8, "ULN2003", fontsize=6.5, ha="center", va="center", color="w")
    rect(ax, 54, 98, -40, -18, fc="#ad1457", ec="k", alpha=0.45)
    ax.text(76, -29, "przetwornica", fontsize=6.5, ha="center", va="center", color="w")
    ir = (4, -6)
    rect(ax, 0, 8, -10, -2, fc=C_IR, ec="k")
    beam(ax, ir, (SENSOR[1], SENSOR[2]))
    ax.text(-62, 40, "wiązka IR ≈ 24°\n(obok płyty, X ≈ 30…45)", fontsize=7, color=C_IR,
            ha="center", bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.8))
    label(ax, (100, -30), "obudowa\n~100 × 68 × 68", (128, -45))
    label(ax, (15, -40), "stopień tylnej ściany\n(miejsce na zacisk statywu)", (118, -74))
    dim(ax, (0, -70), (100, -70), "100", off=(0, -5))
    dim(ax, (108, PLATE_T), (108, -63), "68", off=(6, 0))


def v1_top(ax):
    v = V1
    rect(ax, v["y0"], v["y1"], -v["x"], v["x"], fc=C_BOX, ec="k", alpha=0.25, lw=1.5)
    rect(ax, 20, 89, -26.7, 26.7, fc="none", ec="#1565c0", ls="--")
    rect(ax, 0, 8, 26, 34, fc=C_IR, ec="k")
    ax.annotate("", xy=(SENSOR[1], SENSOR[0]), xytext=(4, 30),
                arrowprops=dict(arrowstyle="->", color=C_IR, lw=1.1, ls="--"))
    ax.text(50, 50, "IR w tylnym prawym narożniku,\nokienko w tylnej ścianie", fontsize=7,
            color=C_IR, ha="center")


def v1_front(ax):
    v = V1
    ax.add_patch(Polygon([(-v["x"], v["z_top"]), (v["x"], v["z_top"]), (v["x"], v["z_bot"]),
                          (-v["x"], v["z_bot"])], closed=True, fc=C_BOX, ec="k", alpha=0.2,
                         lw=1.5, ls="--"))
    ax.add_patch(Circle((0, MOTOR_ZC), MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.3))
    ax.add_patch(Circle((0, AXIS_Z), 9.5, fc=C_COUP, ec="k", alpha=0.7))
    rect(ax, 26, 34, -10, -2, fc=C_IR, ec="k")
    ax.annotate("", xy=(SENSOR[0], SENSOR[2]), xytext=(30, -6),
                arrowprops=dict(arrowstyle="->", color=C_IR, lw=1.0, ls="--"))
    ax.text(0, -70, "obudowa za końcem szyny (przerywana)", fontsize=7, ha="center",
            color=C_BOX)


NOTES1 = (
    "Wariant 1  + najkrótszy wysięg (≈100 mm przed koniec szyny), wszystko w jednym pudełku, silnik i sprzęgło osłonięte, IR wbudowany.\n"
    "           − Arduino leży płasko na dnie (głębokość ≈68 mm pod górą jaskółki); w skrajnym przednim położeniu tylna ściana\n"
    "             przechodzi tuż przed zaciskiem głowicy statywu → stopień w tylnej ścianie (do sprawdzenia na Twojej głowicy).\n"
)


# ============================================================================
# Wariant 2: obudowa jak w v7, ale przesunięta za silnik; IR na osobnym uchwycie
# ============================================================================
V2 = dict(y0=55, y1=171, z_top=0, z_bot=-61, x=34)


def v2_side(ax):
    v = V2
    rect(ax, 0, v["y1"], 0, PLATE_T, fc=C_BASE, ec="k")
    rect(ax, v["y0"], v["y1"], v["z_bot"], v["z_top"], fc=C_BOX, ec="k", alpha=0.25, lw=1.5)
    ax.text((v["y0"] + v["y1"]) / 2, -30, "obudowa jak w v7\n(Arduino, ULN, przetwornica)\n~116 × 68 × 66",
            fontsize=7.5, ha="center", va="center")
    ir = (20, -10)
    rect(ax, 10, 30, -14, -5, fc=C_IR, ec="k")
    beam(ax, ir, (SENSOR[1], SENSOR[2]))
    ax.text(-62, 40, "wiązka IR ≈ 23°\n(obok płyty, X ≈ 40…45)", fontsize=7, color=C_IR,
            ha="center", bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.8))
    label(ax, (20, -5), "osobny uchwyt IR pod prawym\nuchem (X ≈ 33…47)", (60, 22), color=C_IR)
    dim(ax, (0, -70), (171, -70), "≈171", off=(0, -5))
    dim(ax, (178, PLATE_T), (178, -61), "66", off=(6, 0))
    label(ax, (42, -31), "silnik odsłonięty", (-5, -50))


def v2_top(ax):
    v = V2
    rect(ax, 0, v["y1"], -26, 26, fc=C_BASE, ec="k", alpha=0.6)
    ax.add_patch(Polygon([(3.5, 26), (40, 26), (40, 50), (3.5, 50)], closed=True, fc=C_BASE,
                         ec="k", alpha=0.6))
    rect(ax, v["y0"], v["y1"], -v["x"], v["x"], fc=C_BOX, ec="k", alpha=0.25, lw=1.5)
    rect(ax, 10, 30, 33, 47, fc=C_IR, ec="k")
    ax.annotate("", xy=(SENSOR[1], SENSOR[0]), xytext=(20, 40),
                arrowprops=dict(arrowstyle="->", color=C_IR, lw=1.1, ls="--"))
    ax.text(113, 50, "IR pod prawym uchem płyty", fontsize=7, color=C_IR, ha="center")


def v2_front(ax):
    v = V2
    rect(ax, -v["x"], v["x"], v["z_bot"], v["z_top"], fc=C_BOX, ec="k", alpha=0.15, lw=1.2,
         ls="--")
    ax.add_patch(Circle((0, AXIS_Z), 9.5, fc=C_COUP, ec="k", alpha=0.7))
    ax.add_patch(Circle((0, MOTOR_ZC), MOTOR_R, fc=C_MOTOR, ec="k", alpha=0.35))
    rect(ax, 26, 50, 0, PLATE_T, fc=C_BASE, ec="k")
    rect(ax, 33, 47, -14, -5, fc=C_IR, ec="k")
    ax.annotate("", xy=(SENSOR[0], SENSOR[2]), xytext=(40, -10),
                arrowprops=dict(arrowstyle="->", color=C_IR, lw=1.0, ls="--"))
    ax.text(0, -70, "silnik + obudowa dalej z przodu (przerywana)", fontsize=7, ha="center",
            color=C_BOX)


NOTES2 = (
    "Wariant 2  + obudowa i rozkład elektroniki praktycznie jak w v7 (mniej przeprojektowania), pełny skok bez kolizji z głowicą.\n"
    "           − wysięg ≈171 mm przed koniec szyny (trudniej podejść z obiektem), większa dźwignia na zacisku, silnik odsłonięty,\n"
    "             obudowa łatwiej wchodzi w dolną część kadru przy dalszych ujęciach; IR jako osobny element.\n"
)

figure("Wariant 1 – kompaktowa obudowa tuż za końcem szyny (silnik, sprzęgło i IR w środku)",
       v1_side, v1_top, v1_front, NOTES1, "wariant1.png")
figure("Wariant 2 – obudowa jak w v7, przesunięta za silnik; IR na osobnym uchwycie",
       v2_side, v2_top, v2_front, NOTES2, "wariant2.png")
