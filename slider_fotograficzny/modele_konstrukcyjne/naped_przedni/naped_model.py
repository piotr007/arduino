"""Wspólne parametry i bryły zespołu napędu przedniego (CadQuery), wersja 8.

Ten moduł niczego nie eksportuje. Skrypty `baza_napedu.py`,
`obudowa_elektroniki.py` i `zlozenie_podglad.py` importują stąd parametry
i funkcje budujące, więc otwory i obrysy części zawsze do siebie pasują.
Parametry zmieniaj TYLKO tutaj.

Układ współrzędnych (montażowy, fizyczny — tak jak zestaw stoi na statywie):
  Y — oś prowadnicy. Y = 0 to czoło przedniego końca prowadnicy (tu wychodzi
      śruba po zdjęciu korbki). Prowadnica leży w stronę −Y.
      Obiektyw aparatu patrzy w +Y, nad napęd.
  X — w bok; +X = prawa strona patrząc zza aparatu (grip i czujnik pilota
      a6000 / a7 II).
  Z — w górę; Z = 0 to górna płaszczyzna jaskółki Arca prowadnicy (na niej
      leży płyta bazy). Korpus prowadnicy jest niżej, do Z = −14.

Aparat, prowadnica i nasze części przesuwają się razem; nieruchome są tylko
płytka statywowa pod prowadnicą i głowica statywu. Kąt IR do aparatu jest
więc stały — zależy tylko od modelu aparatu.

Układ v8: płyta bazy leży na jaskółce, szczęki obejmują ją od dołu. Przed
czołem prowadnicy wisi pod płytą obudowa elektroniki; płyta jest jej pokrywą.
Ściana silnika, silnik (korpusem w dół) i ULN2003 (pod pokrywą) są wewnątrz
obudowy, przetwornica na przedniej ścianie, płytka IR na zewnątrz prawej
ściany. Ponad płytę (Z = 5) nic nie wystaje.
"""

import math

import cadquery as cq


# ============================================================================
# Prowadnica Koolehaoda W-200 — wartości nominalne, ZMIERZ suwmiarką
# Mocowanie Arca (rail_* … jaw_depth, wymiary szczęk i blokady w build_base)
# sprawdzone wydrukiem v8 2026-12-03 — pasuje idealnie, nie zmieniać.
# ============================================================================
rail_width = 38.0                 # jaskółka i korpus
rail_height = 14.0                # jaskółka 4,9 + korpus 9,1
rail_land_height = 1.9            # pionowy pas pod górną płaszczyzną jaskółki
rail_bevel = 3.0                  # skos 45° w głąb pod pasem (do ±16) — ZMIERZ
lip_cover = 2.0                   # ile skosu obejmuje warga (<= rail_bevel)
lip_flat = 0.5                    # pionowe czoło wargi pod skosem
lip_body_gap = 0.5                # spód wargi ↔ góra korpusu prowadnicy (min.)
arca_fit = 0.5                    # luz łączny rowka (v7: 0,4 i za głęboka warga)
jaw_relief = 0.6                  # pod wargą szczęki odsunięte od korpusu
jaw_depth = 9.0                   # szczęki w dół od płaszczyzny jaskółki
screw_axis_x = 0.0                # oś śruby względem środka prowadnicy — ZMIERZ
screw_axis_z = -9.0               # łożysko Ø9, 0,5 mm nad spodem profilu — ZMIERZ
screw_stub = 12.0                 # wystający czop śruby bez korbki — ZMIERZ
screw_diameter = 4.0              # czop śruby: sprzęgło 5 × 4 mm

# Płytka statywowa pod prowadnicą i zacisk głowicy (atrapy i kontrola kolizji)
tripod_plate = 38.0               # kostka 38 × 38 przykręcona od spodu
tripod_plate_height = 10.0
tripod_front_y = -3.5             # przód płytki w skrajnym przednim położeniu — ZMIERZ
tripod_clamp_overhang = 8.0       # zacisk głowicy wystaje przed płytkę — ZMIERZ
tripod_clamp_drop = 5.0           # góra zacisku pod spodem prowadnicy — ZMIERZ
tripod_clamp_width = 60.0
tripod_clamp_height = 25.0

# Aparat (tylko atrapy i kontrola IR) — szacunek ze zdjęć, ZMIERZ
camera_clamp_y = (-200.0, -150.0)
camera_clamp_width = 50.0
camera_clamp_height = 23.0        # spód aparatu nad jaskółką — zmierzone 2026-12-03
camera_sensors = {                # czujnik pilota w gripie (X, Y, Z)
    "a6000": (45.0, -152.0, 66.0),
    "a7 II": (52.0, -142.0, 97.0),
}

# ============================================================================
# Sprzęgło (kupne, elastyczne 5 × 4 mm, Ø18,5 × 24,5 — zmierzone 2026-12-04)
# ============================================================================
coupler_diameter = 18.5
coupler_length = 24.5
coupler_space = 28.0              # v8: od czoła prowadnicy do ściany silnika

# ============================================================================
# Silnik 28BYJ-48 (rysunek z test_silnika_28byj48/) — korpusem w dół
# ============================================================================
motor_body_diameter = 28.0
motor_body_length = 19.0
motor_shaft_offset = 8.0          # wałek przesunięty od osi korpusu, od strony
                                  # przeciwnej do puszki z przewodami
motor_ear_spacing = 35.0
motor_ear_radius = 3.5
motor_ear_thickness = 1.0         # płaskie, stalowe, w płaszczyźnie czoła — ZMIERZ
motor_boss_diameter = 9.0         # tuleja wokół wałka (zmierzone)
motor_boss_height = 1.5           # nad czołem (zmierzone)
motor_shaft_diameter = 5.0
motor_shaft_length = 10.0         # od czoła korpusu; cały poza tuleją wchodzi
                                  # w sprzęgło (pomiar 2026-12-04: czoło ↔
                                  # czoło prowadnicy 26 = tuleja + sprzęgło)
motor_wirebox_width = 14.6
motor_wirebox_reach = 17.5        # od osi korpusu

# ============================================================================
# Baza (druk: płyta na stole, szczęki i ściana silnika do góry)
# ============================================================================
base_plate = 5.0
corner_radius = 3.0
clamp_length = 60.0               # rowek Arca: Y −60…0
neck_half = 24.0                  # prawa szczęka i szyjka płyty (wiązka IR obok)
jaw_left_x = -30.0                # lewa szczęka grubsza: blokada M4
end_stop_length = 3.0             # palce oporowe o czoło prowadnicy
end_stop_inner = 11.5             # |X| — między palcami mieści się sprzęgło
end_stop_outer = 22.0
end_stop_depth = 10.0             # w dół od Z = 0 (czoło prowadnicy do −14)
coupler_relief = 1.5              # rowek w spodzie płyty nad sprzęgłem
coupler_relief_half = 11.0
motor_wall_thickness = 4.0
motor_wall_margin = 4.0           # ściana szersza od uszu silnika o tyle
motor_wall_bottom_margin = 3.5
motor_z_adjust = 1.5              # owalne otwory: regulacja wysokości ±
motor_boss_hole = 10.0
motor_ear_hole = 3.4              # M3
gusset_thickness = 3.5
gusset_length = 14.0
gusset_depth = 19.5               # w dół od spodu płyty, obok uszu silnika
lock_screw_y = -25.0              # śruba blokady Arca (M4) w lewej szczęce
lock_screw_hole = 4.4
lock_screw_z = -1.0               # dociska pionowy pas jaskółki
lock_nut_flats = 7.3              # M4 + luz
lock_nut_thickness = 3.5
lug_screw_hole = 3.4              # M3 płyta ↔ obudowa

# ============================================================================
# Obudowa elektroniki (druk: dnem na stole, otwarta góra — pokrywą jest płyta)
# ============================================================================
wall = 2.4
floor_thickness = 2.4
box_rear_gap = 4.0                # tylna ściana ↔ ściana silnika: nakrętki uszu
coupler_notch_half = 11.5         # wycięcie U w tylnej ścianie na sprzęgło
coupler_notch_bottom = -20.0
board_clear = 0.8                 # luz wokół płytki Arduino, na stronę
wire_corridor = 4.0               # korytarz na przewody wzdłuż boków Arduino
lug_width = 8.0                   # ucha śrub płyta ↔ obudowa
lug_length = 10.0
lug_flat = 6.0                    # pionowa część ucha, niżej skos 45°
lug_inset = 8.0                   # środek przedniego ucha od czoła obudowy
rear_lug_x = 29.0                 # środek tylnego ucha (wystaje do tyłu)
lug_pilot = 2.6                   # M3 wkręcany w PLA (4,0 pod wtopkę M3)
lug_pilot_depth = 9.0
standoff_height = 5.0
standoff_diameter = 7.0
# Płytki: śruby M3 stożkowe (DIN 965 / ISO 10642), nakrętka po stronie
# elementów. Pogłębienie 90° drukuje się bez podpór (skos 45°).
standoff_hole = 3.4               # przelot M3
csk_diameter = 6.6                # średnica pogłębienia na licu
csk_recess = 0.3                  # łeb schowany pod licem
arduino_peg_hole = 1              # indeks otworu przy listwie D8–D13: kołek
                                  # ustalający zamiast śruby; None = śruba
peg_diameter = 2.8
peg_height = 2.5                  # nad słupkiem (płytka 1,6 + zapas)

# Arduino UNO R4 WiFi (ABX00087): obrys i otwory jak UNO R3. Leży na dnie,
# krawędzią z USB-C do przodu (+Y), listwa cyfrowa po prawej (+X).
arduino_length = 68.58            # oś x płytki, od krawędzi z USB-C
arduino_width = 53.34             # oś y płytki, od listwy zasilania
arduino_thickness = 1.6
arduino_holes = [(13.97, 2.54), (15.24, 50.80), (66.04, 7.62), (66.04, 35.56)]
arduino_front_gap = 3.0           # krawędź z USB-C ↔ ściana; gniazdo DC wystaje
usb_c_center_y = 37.9             # ZMIERZ
usb_opening = (13.0, 8.0)         # szer. × wys. pod wtyk z osłoną
jack_center_y = 7.9               # gniazdo DC 5,5/2,1 — ZMIERZ
jack_center_above_board = 6.5
jack_opening = (12.0, 13.0)
arduino_header_height = 8.5       # listwy żeńskie nad PCB
# Strefa wtyków Dupont nad listwami Arduino (wyznacza głębokość obudowy)
dupont_top = 22.5                 # góra wtyku nad PCB Arduino
dupont_bend = 4.0                 # zagięcie przewodu nad wtykiem
dupont_right_x = (17.29, 65.02)   # listwa cyfrowa (D3 IR, D8–D11 ULN)
dupont_left_x = (26.42, 46.74)    # listwa zasilania (VIN, GND); A0–A5 wolne

# ULN2003 (typowo 35 × 32 mm; otwory ZMIERZ) — pod pokrywą, elementami
# w dół, na 4 słupkach płyty. Śruby M3 stożkowe od góry płyty.
uln_length = 35.0                 # w osi X
uln_width = 32.0                  # w osi Y
uln_hole_inset = 2.5
uln_post_height = 5.0
uln_parts = 20.0                  # elementy + wtyki (IN1–IN4, silnik) pod
                                  # płytką — ZMIERZ; wyznacza głębokość obudowy
uln_center_x = 10.0               # w prawo: z lewej gniazdo DC
uln_motor_gap = 2.0               # odstęp od czoła korpusu silnika
uln_dupont_gap = 1.5              # spód ULN ↔ strefa wtyków Arduino

# Przetwornica Joy-IT SBC-Buck02 (9–35 V → 5 V / 5 A) dla silnika i IR.
# Pionowo na przedniej ścianie, od wewnątrz; elementy do tyłu (−Y), zacisk
# przy prawym końcu (+X), wejście przewodów z prawej. Śruby M3 × 12 z łbem
# stożkowym od zewnątrz ściany, nakrętki od strony elementów.
# Moduł lokalnie: x wzdłuż 46 od krawędzi z zaciskiem, y wzdłuż 31 (widok od
# strony elementów, x w prawo, y w dół zdjęcia). Montażowo: x → −X, y → +Z.
buck_length = 46.0
buck_width = 31.0
buck_pcb = 1.6
buck_parts = 16.0                 # najwyższy element nad PCB (całość 19) — ZMIERZ
buck_leads = 2.0                  # końcówki THT po stronie lutów
buck_holes = [(3.9, 4.0), (3.9, 27.2), (40.4, 15.6)]   # Ø3,2, ze zdjęcia — ZMIERZ
buck_terminal = (0.9, 9.0, 7.3, 23.1)   # zacisk IN+ / GND / OUT: x0, x1, y0, y1
buck_terminal_height = 10.0
buck_top_gap = 2.0                # górna krawędź modułu ↔ pokrywa
buck_post_height = 3.5            # słupki na ścianie pod stroną lutów
buck_post_diameter = 5.5          # od spodu skos 45° (druk bez podpór)
buck_clear = 1.5                  # min. odstęp modułu od ULN i wtyków Dupont

# Gniazdo DC 5,5/2,1 przykręcane (np. DC-022B, gwint ~M11 — ZMIERZ) w lewej
# ścianie (X−), wysoko. Zasila przetwornicę i VIN Arduino.
dc_panel_hole = 11.0
dc_panel_y = 70.0                 # środek w osi Y
dc_panel_z = -10.0                # środek (pokrywa na Z = 0)
dc_panel_nut = 16.0               # nakrętka po przekątnej (strefa wolna)
dc_panel_collar = 13.0            # kołnierz na zewnątrz ściany
dc_panel_depth = 20.0             # korpus z lutówkami za ścianą

# ============================================================================
# Płytka IR Adafruit 5990 — na zewnątrz prawej ściany obudowy
# ============================================================================
pcb_length = 25.4                 # oś x płytki; JST przy x = 0
pcb_width = 17.78
pcb_thickness = 1.6
pcb_holes = [(22.733, 2.921), (22.86, 15.24)]   # M2,5, po stronie diod
pcb_rest_pads = [(2.0, 3.6), (2.0, 14.2)]       # podpórki przy JST
jst_center_y = 8.89
# Diody nadawcze (plik .brd Adafruit): D5 = LED_1206_SIDE przy krawędzi
# x = 25,4, świeci w płaszczyźnie płytki w kierunku +x; D4 i odbiornik
# patrzą prostopadle (tu: na zewnątrz, w +X).
side_led_xy = (24.892, 8.89)      # czoło D5 na krawędzi płytki
receiver_xy = (14.73, 8.89)       # odbiornik 38 kHz („pionowy”, patrzy w +z)
receiver_diameter = 5.0           # przybliżony obrys odbiornika w atrapie
ir_parts_height = 7.2 - pcb_thickness   # najwyższe elementy (Mouser: 7,2 z PCB)
side_led_height = 0.55            # oś świecenia D5 nad przodem płytki
ir_beam_elevation = 27.0          # oś D5 nad płaszczyzną prowadnicy
                                  # (a6000 ok. 22°, a7 II ok. 31,5°)
ir_standoff = 3.0                 # tył płytki ↔ lico prawej ściany
ir_standoff_diameter = 5.0
ir_rest_pad_diameter = 3.5
ir_origin_y = 55.5                # narożnik płytki x = 0, y = 0 (przy JST,
ir_origin_z = -11.5               # górna krawędź), tył PCB
# Płytka: 2 × M2,5 × 12, łby wewnątrz obudowy, nakrętki nylonowe
# (DIN 985, wys. 3,8) na przodzie płytki.
ir_screw_hole = 2.8
ir_screw_head_diameter = 5.2
ir_screw_head_height = 2.5
ir_screw_length = 12.0
ir_nut_height = 3.8
ir_cable_hole = 7.0               # przepust kabla JST do obudowy
ir_cable_y = 62.0
ir_cable_z = -31.0
plug_reach = 5.0                  # wtyk JST PH wystaje poza krawędź płytki
plug_axis_height = 4.0            # oś wtyku nad tyłem płytki


# ============================================================================
# Wymiary pochodne — nie edytuj
# ============================================================================
slot_half = (rail_width + arca_fit) / 2
lip_inner = slot_half - lip_cover
lip_bottom_z = -(rail_land_height + lip_cover + lip_flat)
rail_dovetail_height = rail_land_height + rail_bevel
jaw_inner = rail_width / 2 + jaw_relief

wall_y0 = coupler_space
wall_y1 = coupler_space + motor_wall_thickness
motor_body_y1 = wall_y1 + motor_body_length
motor_body_z = screw_axis_z - motor_shaft_offset
motor_wall_half = motor_ear_spacing / 2 + motor_ear_radius + motor_wall_margin
motor_wall_bottom = min(
    screw_axis_z - motor_boss_hole / 2,
    motor_body_z - motor_ear_radius,
) - motor_z_adjust - motor_wall_bottom_margin

# Obudowa w osi Y: tylna ściana tuż za ścianą silnika, dalej silnik, ULN2003
# pod pokrywą, przetwornica na przedniej ścianie.
inner_rear = wall_y0 - box_rear_gap
y_rear = inner_rear - wall
uln_y0 = motor_body_y1 + uln_motor_gap
uln_y1 = uln_y0 + uln_width
uln_center_y = (uln_y0 + uln_y1) / 2
uln_x0 = uln_center_x - uln_length / 2
uln_x1 = uln_center_x + uln_length / 2
buck_face_y = uln_y1 + buck_clear                       # czoło elementów
buck_pcb_y0 = buck_face_y + buck_parts                  # strona elementów
buck_pcb_y1 = buck_pcb_y0 + buck_pcb                    # strona lutów
inner_front = buck_pcb_y1 + buck_post_height
y_front = inner_front + wall
board_front = inner_front - arduino_front_gap
board_rear = board_front - arduino_length

inner_width = arduino_width + 2 * (board_clear + wire_corridor)
box_width = inner_width + 2 * wall
w2 = box_width / 2

# Obudowa w osi Z: pokrywa na Z = 0; ULN wisi pod nią, pod ULN strefa wtyków
# Dupont, pod nią Arduino na słupkach.
box_top = 0.0
uln_board_z1 = box_top - uln_post_height
uln_board_z0 = uln_board_z1 - 1.6
uln_bottom = uln_board_z0 - uln_parts
dupont_zone_top = uln_bottom - uln_dupont_gap
board_top_z = dupont_zone_top - dupont_top - dupont_bend
board_bottom_z = board_top_z - arduino_thickness
floor_top = board_bottom_z - standoff_height
box_bottom = floor_top - floor_thickness
inner_height = box_top - floor_top

# Strefy wtyków Dupont (X: listwa ± 1 mm, Y: zakres listwy)
dupont_right_zone_x = (arduino_width - 3.8 - 1.0 - arduino_width / 2,
                       arduino_width - 1.3 + 1.0 - arduino_width / 2)
dupont_left_zone_x = (1.3 - 1.0 - arduino_width / 2,
                      3.8 + 1.0 - arduino_width / 2)
dupont_right_zone_y = (board_front - dupont_right_x[1],
                       board_front - dupont_right_x[0])
dupont_left_zone_y = (board_front - dupont_left_x[1],
                      board_front - dupont_left_x[0])

# Przetwornica: prawy koniec (zacisk) przed strefą wtyków listwy cyfrowej.
buck_x1 = dupont_right_zone_x[0] - buck_clear
buck_x0 = buck_x1 - buck_length
buck_top_z = box_top - buck_top_gap
buck_bottom_z = buck_top_z - buck_width

front_lugs = [(sx * (w2 + lug_width / 2), y_front - lug_inset) for sx in (-1, 1)]
rear_lugs = [(sx * rear_lug_x, y_rear - lug_length / 2) for sx in (-1, 1)]
lug_positions = front_lugs + rear_lugs
uln_holes = [
    (uln_center_x + sx * (uln_length / 2 - uln_hole_inset),
     uln_center_y + sy * (uln_width / 2 - uln_hole_inset))
    for sx in (-1, 1) for sy in (-1, 1)
]

# IR. Płytka lokalnie: x = 25,4 (JST → D5), y = 17,78, z = normalna przodu,
# tył płytki na z = 0. Montażowo (obrót właściwy):
#   x → (0, −cos el, sin el)  — oś D5, do tyłu i w górę, na aparat
#   y → (0, −sin el, −cos el) — w dół i do tyłu
#   z → (1, 0, 0)             — przód płytki (D4, odbiornik) na zewnątrz
_el = math.radians(ir_beam_elevation)
_c, _s = math.cos(_el), math.sin(_el)
ir_ex = (0.0, -_c, _s)
ir_ey = (0.0, -_s, -_c)
ir_ez = (1.0, 0.0, 0.0)
ir_back_x = w2 + ir_standoff
ir_origin = (ir_back_x, ir_origin_y, ir_origin_z)


def pcb_point(x, y, z):
    """Punkt z układu płytki IR -> montażowy."""
    return tuple(o + x * a + y * b + z * c
                 for o, a, b, c in zip(ir_origin, ir_ex, ir_ey, ir_ez))


def ir_beam():
    """Jednostkowa oś świecenia D5."""
    return ir_ex


def side_led_point():
    """Czoło diody bocznej D5 w układzie montażowym."""
    return pcb_point(side_led_xy[0], side_led_xy[1],
                     pcb_thickness + side_led_height)


def buck_point(x, y):
    """Punkt modułu przetwornicy (x, y) -> montażowy (X, Z)."""
    return (buck_x1 - x, buck_bottom_z + y)


def _overlap(a0, a1, b0, b1, gap=0.0):
    return a0 < b1 + gap and b0 < a1 + gap


# ============================================================================
# Kontrole — przy błędzie zmień parametry z komunikatu
# ============================================================================
assert lip_cover <= rail_bevel, "Warga szersza niż skos jaskółki"
assert -lip_bottom_z <= rail_dovetail_height - lip_body_gap + 1e-9, (
    "Warga za głęboka: wchodzi na korpus prowadnicy (błąd v7)"
)
assert jaw_depth < rail_height and end_stop_depth < rail_height, (
    "Szczęki lub palce sięgają płytki statywowej"
)
assert end_stop_inner >= coupler_diameter / 2 + 1.5, "Palce oporowe przy sprzęgle"
assert screw_axis_z + coupler_diameter / 2 <= coupler_relief - 0.5, (
    "Sprzęgło ociera o płytę — pogłęb coupler_relief"
)
assert coupler_relief_half >= coupler_diameter / 2 + 1.0
assert coupler_relief <= base_plate - 3.0, "Za cienka płyta nad sprzęgłem"
assert coupler_space - 0.5 - coupler_length >= 2.0, "Sprzęgło przy czole prowadnicy"
assert coupler_notch_half >= coupler_diameter / 2 + 1.5 and (
    coupler_notch_bottom <= screw_axis_z - coupler_diameter / 2 - 1.0
), "Wycięcie tylnej ściany ciasne dla sprzęgła"
assert motor_body_z + motor_body_diameter / 2 + motor_z_adjust <= box_top - 1.0, (
    "Korpus silnika ociera o pokrywę"
)
assert motor_wall_half <= inner_width / 2 - 3.0, "Ściana silnika przy bokach obudowy"
assert motor_wall_half - gusset_thickness >= (
    motor_ear_spacing / 2 + motor_ear_radius + 0.4
), "Wzmocnienie ściany silnika na uchu silnika"
assert y_rear - lug_length >= tripod_front_y + tripod_clamp_overhang + 3.0, (
    "Ucha obudowy przy zacisku statywu"
)
assert jaw_left_x <= -slot_half - lock_nut_thickness - 6.0, "Za cienka lewa szczęka"
assert board_rear >= inner_rear + board_clear, "Arduino nie mieści się w obudowie"
assert all(y > wall_y1 + standoff_diameter / 2 for y in
           [board_front - hx for hx, _ in arduino_holes]), (
    "Słupek Arduino pod ścianą silnika"
)
assert motor_wall_bottom > board_top_z + arduino_header_height + 3.0
assert dupont_zone_top <= uln_bottom - uln_dupont_gap + 1e-9
assert dupont_zone_top <= -gusset_depth - 1.5, "Wtyki Dupont pod wzmocnieniem"
assert dupont_right_zone_y[0] > wall_y1 + 1.0, "Wtyki Dupont pod ścianą silnika"
assert motor_body_z - motor_wirebox_reach > board_top_z + arduino_header_height + 3.0, (
    "Puszka silnika na płytce Arduino"
)
assert uln_x1 - uln_hole_inset + standoff_diameter / 2 <= inner_width / 2 - 1.0, (
    "Słupki ULN2003 przy prawej ścianie"
)
# Przetwornica: przed strefą wtyków listwy cyfrowej albo obok niej w X.
assert (buck_face_y >= dupont_right_zone_y[1] + buck_clear
        or buck_x1 <= dupont_right_zone_x[0] - buck_clear + 1e-9
        or buck_bottom_z >= dupont_zone_top + buck_clear)
assert buck_x0 >= -inner_width / 2 + 1.0, "Przetwornica nie mieści się w obudowie"
assert buck_face_y >= dupont_left_zone_y[1] + buck_clear or (
    buck_bottom_z >= dupont_zone_top + buck_clear
)
assert buck_bottom_z >= board_top_z + 11.0 + buck_clear, (
    "Przetwornica na gnieździe DC Arduino"
)
assert buck_post_height >= buck_leads + 1.0, "Za niskie słupki przetwornicy"
assert csk_recess + (csk_diameter - standoff_hole) / 2 <= wall - 0.4, (
    "Pogłębienie przebija ścianę"
)
_csk_r = csk_diameter / 2
_usb = (usb_c_center_y - arduino_width / 2, board_top_z + 1.6, *usb_opening)
_jack = (jack_center_y - arduino_width / 2,
         board_top_z + jack_center_above_board, *jack_opening)
for _hx, _hy in buck_holes:
    _x, _z = buck_point(_hx, _hy)
    assert abs(_x) + _csk_r <= w2 - corner_radius, "Łeb śruby przetwornicy na narożniku"
    assert _z + _csk_r <= box_top - 0.5, "Łeb śruby przetwornicy przy pokrywie"
    for _ox, _oz, _ow, _oh in (_usb, _jack):
        assert not (_overlap(_x - _csk_r, _x + _csk_r, _ox - _ow / 2, _ox + _ow / 2, 1.0)
                    and _overlap(_z - _csk_r, _z + _csk_r, _oz - _oh / 2, _oz + _oh / 2, 1.0)), (
            "Łeb śruby przetwornicy przy otworze USB-C / DC"
        )
assert dc_panel_z + dc_panel_nut / 2 <= box_top - 1.0, "Nakrętka gniazda DC przy pokrywie"
assert -inner_width / 2 + dc_panel_depth + 2.0 <= uln_x0, "Gniazdo DC zahacza o ULN2003"
assert dc_panel_y - dc_panel_nut / 2 >= wall_y1 + gusset_length + 1.0, (
    "Gniazdo DC przy wzmocnieniu ściany silnika"
)
assert dc_panel_y + dc_panel_nut / 2 <= buck_face_y - 1.0, "Gniazdo DC przy przetwornicy"
assert dc_panel_z - dc_panel_nut / 2 >= dupont_zone_top + 1.0, "Gniazdo DC nad wtykami"
assert dc_panel_y + dc_panel_collar / 2 < front_lugs[0][1] - lug_length / 2, (
    "Kołnierz gniazda DC przy uchu obudowy"
)

# IR: łby śrub wewnątrz obudowy, podpórki na płaskiej ścianie, płytka nie
# wystaje ponad pokrywę, wiązka mija płytę (sprawdza też zlozenie_podglad).
_head_r = ir_screw_head_diameter / 2
for _px, _py in pcb_holes:
    _, _y, _z = pcb_point(_px, _py, 0.0)
    assert _y - _head_r >= inner_rear + 0.5, "Łeb śruby IR przy tylnej ścianie"
    assert _z + _head_r <= box_top - 1.0, "Łeb śruby IR przy pokrywie"
    assert _y - ir_standoff_diameter / 2 >= y_rear + corner_radius
for _px, _py in pcb_holes + pcb_rest_pads:
    _, _y, _z = pcb_point(_px, _py, 0.0)
    assert _z - ir_standoff_diameter * 0.75 >= box_bottom + 2.0
assert inner_width / 2 - ir_screw_head_height >= motor_wall_half + 2.0, (
    "Łby śrub IR przy ścianie silnika"
)
_corners = [pcb_point(x, y, 0.0) for x in (0.0, pcb_length) for y in (0.0, pcb_width)]
assert max(p[2] for p in _corners) <= box_top + 2.0, "Płytka IR wystaje nad płytę"
assert min(p[1] for p in _corners) >= y_rear + corner_radius, (
    "Płytka IR za tylną ścianą obudowy"
)
assert wall + ir_standoff + pcb_thickness + ir_nut_height <= ir_screw_length + 0.01, (
    "Za krótka śruba płytki IR"
)
assert ir_cable_z + ir_cable_hole / 2 <= uln_bottom - 0.5 or not _overlap(
    ir_cable_y - ir_cable_hole / 2, ir_cable_y + ir_cable_hole / 2, uln_y0, uln_y1
), "Przepust IR przy ULN2003"


# ============================================================================
# Pomocnicze bryły
# ============================================================================
def block(x0, x1, y0, y1, z0, z1, r=0.0):
    b = (
        cq.Workplane("XY")
        .box(x1 - x0, y1 - y0, z1 - z0, centered=False)
        .translate((x0, y0, z0))
    )
    return b.edges("|Z").fillet(r) if r > 0 else b


def cyl_z(x, y, z0, z1, d):
    return cq.Workplane("XY", origin=(x, y, z0)).circle(d / 2).extrude(z1 - z0)


def cyl_y(x, z, y0, y1, d):
    # Płaszczyzna XZ wyciąga w −Y, więc start od y1.
    return (
        cq.Workplane("XZ", origin=(0, y1, 0)).center(x, z)
        .circle(d / 2).extrude(y1 - y0)
    )


def cyl_x(y, z, x0, x1, d):
    return (
        cq.Workplane("YZ", origin=(x0, 0, 0)).center(y, z)
        .circle(d / 2).extrude(x1 - x0)
    )


def _teardrop(d, x, z):
    r = d / 2
    k = r / math.sqrt(2)
    return [(x - k, z - k), (x, z - r * math.sqrt(2)), (x + k, z - k), (x, z)]


def boss_x(y, z, x0, x1, d, skirt_end):
    """Słupek wzdłuż X wystający ze ściany, od spodu skos 45° (łza ostrzem
    w dół) od x0 do skirt_end — drukuje się na pionowej ścianie bez podpór."""
    skirt = (
        cq.Workplane("YZ", origin=(x0, 0, 0))
        .polyline(_teardrop(d, y, z)).close()
        .extrude(skirt_end - x0)
    )
    return cyl_x(y, z, x0, x1, d).union(skirt)


def boss_y(x, z, y0, y1, d, skirt_start):
    """Słupek wzdłuż Y (y0 < y1, ściana przy y1), skos 45° od skirt_start
    do y1."""
    skirt = (
        cq.Workplane("XZ", origin=(0, y1, 0))
        .polyline(_teardrop(d, x, z)).close()
        .extrude(y1 - skirt_start)
    )
    return cyl_y(x, z, y0, y1, d).union(skirt)


def slot_y(x, z, y0, y1, d, length):
    """Pionowy owal (długość w osi Z) przez ścianę prostopadłą do Y."""
    return (
        cq.Workplane("XZ", origin=(0, y1, 0)).center(x, z)
        .slot2D(length, d, 90).extrude(y1 - y0)
    )


def countersink(x, y, z, direction):
    """Pogłębienie 90° pod łeb M3 stożkowy; direction = oś w głąb materiału,
    (x, y, z) = punkt na licu."""
    d = cq.Vector(*direction)
    p = cq.Vector(x, y, z)
    recess = cq.Solid.makeCylinder(_csk_r, csk_recess + 1.0, p - d * 1.0, d)
    cone = cq.Solid.makeCone(_csk_r, 1.0, _csk_r - 1.0, p + d * csk_recess, d)
    return cq.Workplane().add(recess).union(cq.Workplane().add(cone))


def arca_slot_profile():
    """Przekrój rowka (X, Z) pod płytą; sufit rowka na Z = 0."""
    s = slot_half
    land = -rail_land_height
    tip = land - lip_cover
    deep = -jaw_depth - 1.0
    half = [(s, 0.0), (s, land), (lip_inner, tip), (lip_inner, lip_bottom_z),
            (jaw_inner, lip_bottom_z), (jaw_inner, deep)]
    return [(-x, z) for x, z in half] [::-1] + half


def pcb_frame(wp):
    """Bryła w układzie płytki IR -> montażowy."""
    loc = cq.Location(cq.Plane(origin=ir_origin, xDir=ir_ex, normal=ir_ez))
    return cq.Workplane("XY").newObject([wp.val().moved(loc)])


# ============================================================================
# Część 1: baza napędu (płyta-pokrywa, szczęki Arca, ściana silnika)
# ============================================================================
def build_base():
    t = base_plate
    yl = y_rear - lug_length
    outline = [
        (jaw_left_x, -clamp_length), (neck_half, -clamp_length),
        (neck_half, yl), (w2, yl), (w2, y_front), (-w2, y_front),
        (-w2, yl), (-neck_half, yl), (-neck_half, 0.0), (jaw_left_x, 0.0),
    ]
    base = (cq.Workplane("XY").polyline(outline).close().extrude(t)
            .edges("|Z").fillet(2.0))
    for lx, ly in front_lugs:
        sx = 1 if lx > 0 else -1
        x_in, x_out = sx * (w2 - 3.0), sx * (w2 + lug_width)
        base = base.union(block(min(x_in, x_out), max(x_in, x_out),
                                ly - lug_length / 2, ly + lug_length / 2,
                                0.0, t, 2.0))

    base = add_arca_and_motor_mount(base)

    for px, py in uln_holes:
        base = base.union(cyl_z(px, py, -uln_post_height, 0.1, standoff_diameter))
        base = base.cut(cyl_z(px, py, -uln_post_height - 1.0, t + 1.0,
                              standoff_hole))
        base = base.cut(countersink(px, py, t, (0, 0, -1)))
    for lx, ly in lug_positions:
        base = base.cut(cyl_z(lx, ly, -1.0, t + 1.0, lug_screw_hole))
    return base


def add_arca_mount(base, lock_hole=lock_screw_hole, lock_flats=lock_nut_flats,
                   lock_thickness=lock_nut_thickness):
    """Sprawdzone w v8 szczęki, blokada i palce oporowe na zadanej płycie.
    Domyślnie blokada M4 jak w v8; inna śruba przez lock_* (otwór, nakrętka)."""
    # Szczęki pod płytą, rowek Arca otwarty od tyłu (wsuwanie od przodu
    # prowadnicy), palce oporowe o czoło prowadnicy po bokach sprzęgła.
    # Bez zakładki w Z: zaokrąglenia r2 szczęk i płyty pokrywałyby się
    # (współbieżne walce psują operację boolowską w OCC).
    base = base.union(block(jaw_left_x, neck_half, -clamp_length, 0.0,
                            -jaw_depth, 0.0, 2.0))
    for sx in (-1, 1):
        x0, x1 = sorted((sx * end_stop_inner, sx * end_stop_outer))
        base = base.union(block(x0, x1, -0.1, end_stop_length,
                                -end_stop_depth, 0.1))
    slot = (
        cq.Workplane("XZ")
        .polyline(arca_slot_profile()).close()
        .extrude(clamp_length + 1.0)
    )
    base = base.cut(slot)

    # Blokada Arca w lewej szczęce, kieszeń nakrętki od dołu szczęki.
    base = base.cut(cyl_x(lock_screw_y, lock_screw_z, jaw_left_x - 1.0,
                          -slot_half + 1.0, lock_hole))
    nut_corner = lock_flats / math.cos(math.radians(30))
    nut_x = (jaw_left_x - slot_half) / 2
    return base.cut(block(
        nut_x - lock_thickness / 2, nut_x + lock_thickness / 2,
        lock_screw_y - lock_flats / 2, lock_screw_y + lock_flats / 2,
        -jaw_depth - 1.0, lock_screw_z + nut_corner / 2 + 0.2,
    ))


def add_gussets(base, y_from):
    """Dwa trójkątne wzmocnienia ściany silnika od strony korpusu (Y > y_from)."""
    for sx in (-1, 1):
        x0 = motor_wall_half - gusset_thickness if sx > 0 else -motor_wall_half
        gusset = (
            cq.Workplane("YZ", origin=(x0, 0, 0))
            .polyline([(y_from - 0.1, 0.1), (y_from + gusset_length, 0.1),
                       (y_from - 0.1, -gusset_depth)])
            .close()
            .extrude(gusset_thickness)
        )
        base = base.union(gusset)
    return base


def add_motor_wall_v8(base):
    """Ściana silnika v8: korpus za ścianą, tuleja i wałek przez owal Ø10."""
    base = base.union(block(-motor_wall_half, motor_wall_half, wall_y0, wall_y1,
                            motor_wall_bottom, 0.1))
    base = add_gussets(base, wall_y1)

    # Rowek nad sprzęgłem w spodzie płyty.
    base = base.cut(block(-coupler_relief_half, coupler_relief_half,
                          0.5, wall_y0, -1.0, coupler_relief))

    # Ściana silnika: owal na tuleję/wałek i owalne otwory uszu.
    base = base.cut(slot_y(screw_axis_x, screw_axis_z,
                           wall_y0 - 0.1, wall_y1 + 0.1, motor_boss_hole,
                           motor_boss_hole + 2 * motor_z_adjust))
    for sx in (-1, 1):
        base = base.cut(slot_y(screw_axis_x + sx * motor_ear_spacing / 2,
                               motor_body_z, wall_y0 - 0.1, wall_y1 + 0.1,
                               motor_ear_hole,
                               motor_ear_hole + 2 * motor_z_adjust))

    return base


def add_arca_and_motor_mount(base):
    """Mocowanie Arca i ściana silnika v8 (model odniesienia i widoki v8)."""
    return add_motor_wall_v8(add_arca_mount(base))


# ============================================================================
# Część 2: obudowa elektroniki
# ============================================================================
def build_box():
    i2 = inner_width / 2
    box = block(-w2, w2, y_rear, y_front, box_bottom, box_top, corner_radius)

    # Ucha: przednie na bokach, tylne wystają do tyłu; od spodu skos 45°.
    for lx, ly in front_lugs:
        sx = 1 if lx > 0 else -1
        pts = [
            (w2 - 1.0, box_top),
            (w2 + lug_width, box_top),
            (w2 + lug_width, box_top - lug_flat),
            (w2 - 1.0, box_top - lug_flat - lug_width - 1.0),
        ]
        box = box.union(
            cq.Workplane("XZ", origin=(0, ly + lug_length / 2, 0))
            .polyline([(sx * x, z) for x, z in pts]).close()
            .extrude(lug_length)
        )
    for lx, _ in rear_lugs:
        pts = [
            (y_rear + 1.0, box_top),
            (y_rear - lug_length, box_top),
            (y_rear - lug_length, box_top - lug_flat),
            (y_rear + 1.0, box_top - lug_flat - lug_length - 1.0),
        ]
        box = box.union(
            cq.Workplane("YZ", origin=(lx - lug_width / 2, 0, 0))
            .polyline(pts).close().extrude(lug_width)
        )

    box = box.cut(block(-i2, i2, inner_rear, inner_front, floor_top,
                        box_top + 1.0, corner_radius - wall + 0.4))
    for lx, ly in lug_positions:
        box = box.cut(cyl_z(lx, ly, box_top - lug_pilot_depth, box_top + 1.0,
                            lug_pilot))

    # Wycięcie U w tylnej ścianie: sprzęgło i czop śruby zostają na zewnątrz.
    h = coupler_notch_half
    zc = coupler_notch_bottom + h
    box = box.cut(block(-h, h, y_rear - 1.0, inner_rear + 1.0, zc,
                        box_top + 1.0))
    box = box.cut(cyl_y(screw_axis_x, zc, y_rear - 1.0, inner_rear + 1.0, 2 * h))

    # Arduino: słupki na dnie, M3 stożkowe od spodu, kołek przy D8–D13.
    posts = [(hy - arduino_width / 2, board_front - hx) for hx, hy in arduino_holes]
    post_top = floor_top + standoff_height
    for i, (px, py) in enumerate(posts):
        box = box.union(cyl_z(px, py, floor_top - 0.1, post_top,
                              standoff_diameter))
        if i == arduino_peg_hole:
            box = box.union(cyl_z(px, py, post_top - 0.1, post_top + peg_height,
                                  peg_diameter).faces(">Z").chamfer(0.4))
            continue
        box = box.cut(cyl_z(px, py, box_bottom - 1.0, post_top + 0.1,
                            standoff_hole))
        box = box.cut(countersink(px, py, box_bottom, (0, 0, 1)))

    def front_opening(x, z, w, h):
        tool = block(x - w / 2, x + w / 2, inner_front - 0.5, y_front + 1.0,
                     z - h / 2, z + h / 2)
        return tool.edges("|Y").fillet(min(2.0, min(w, h) / 2 - 0.5))

    box = box.cut(front_opening(*_usb))
    box = box.cut(front_opening(*_jack))

    # Przetwornica na przedniej ścianie: słupki ze skosem od spodu, przelot
    # M3 i pogłębienie 90° od zewnątrz (łeb schowany w ścianie).
    for hx, hy in buck_holes:
        x, z = buck_point(hx, hy)
        box = box.union(boss_y(x, z, buck_pcb_y1, inner_front + 0.5,
                               buck_post_diameter, buck_pcb_y1 + 1.0))
    for hx, hy in buck_holes:
        x, z = buck_point(hx, hy)
        box = box.cut(cyl_y(x, z, buck_pcb_y1 - 0.1, y_front + 1.0, standoff_hole))
        box = box.cut(countersink(x, y_front, z, (0, -1, 0)))

    box = box.cut(cyl_x(dc_panel_y, dc_panel_z, -w2 - 1.0, -i2 + 0.5,
                        dc_panel_hole))

    # Płytka IR na zewnątrz prawej ściany: tuleje M2,5 i podpórki przy JST
    # (skos 45° od spodu), przepust kabla.
    for (px, py), d in ([(p, ir_standoff_diameter) for p in pcb_holes]
                        + [(p, ir_rest_pad_diameter) for p in pcb_rest_pads]):
        _, y, z = pcb_point(px, py, 0.0)
        box = box.union(boss_x(y, z, w2 - 0.5, ir_back_x, d, ir_back_x - 0.5))
    for px, py in pcb_holes:
        _, y, z = pcb_point(px, py, 0.0)
        box = box.cut(cyl_x(y, z, i2 - 1.0, ir_back_x + 0.1, ir_screw_hole))
    box = box.cut(cyl_x(ir_cable_y, ir_cable_z, i2 - 1.0, w2 + 1.0,
                        ir_cable_hole))
    return box


# ============================================================================
# Atrapy do podglądu złożenia (nie drukować)
# ============================================================================
def dummy_rail(length=200.0):
    h = rail_width / 2
    land = -rail_land_height
    neck = h - rail_bevel
    body = land - rail_bevel
    pts = [(-h, 0.0), (h, 0.0), (h, land), (neck, body), (h, body),
           (h, -rail_height), (-h, -rail_height), (-h, body), (-neck, body),
           (-h, land)]
    return cq.Workplane("XZ").polyline(pts).close().extrude(length)


def dummy_tripod_plate():
    y1 = tripod_front_y
    h = tripod_plate / 2
    return block(-h, h, y1 - tripod_plate, y1,
                 -rail_height - tripod_plate_height, -rail_height)


def dummy_tripod_clamp():
    y1 = tripod_front_y + tripod_clamp_overhang
    y0 = tripod_front_y - tripod_plate - tripod_clamp_overhang
    top = -rail_height - tripod_clamp_drop
    h = tripod_clamp_width / 2
    return block(-h, h, y0, y1, top - tripod_clamp_height, top)


def dummy_camera_clamp():
    y0, y1 = camera_clamp_y
    h = camera_clamp_width / 2
    return block(-h, h, y0, y1, 0.0, camera_clamp_height)


def dummy_camera_sensors():
    out = None
    for p in camera_sensors.values():
        s = cq.Workplane("XY").sphere(3.0).translate(p)
        out = s if out is None else out.union(s)
    return out


def dummy_screw():
    return cyl_y(screw_axis_x, screw_axis_z, 0.0, screw_stub, screw_diameter)


def dummy_coupler(y1=wall_y0 - 0.5):
    return cyl_y(screw_axis_x, screw_axis_z, y1 - coupler_length, y1,
                 coupler_diameter)


def dummy_motor(face_y=wall_y1):
    """Silnik czołem (płaszczyzną uszu) w face_y, korpus w +Y."""
    cx, cz = screw_axis_x, motor_body_z
    body = cyl_y(cx, cz, face_y, face_y + motor_body_length, motor_body_diameter)
    ears = (
        cq.Workplane("XZ", origin=(0, face_y + motor_ear_thickness, 0))
        .center(cx, cz)
        .slot2D(motor_ear_spacing + 2 * motor_ear_radius, 2 * motor_ear_radius)
        .extrude(motor_ear_thickness)
    )
    boss = cyl_y(cx, screw_axis_z, face_y - motor_boss_height, face_y,
                 motor_boss_diameter)
    shaft = cyl_y(cx, screw_axis_z, face_y - motor_shaft_length,
                  face_y - motor_boss_height, motor_shaft_diameter)
    zb = cz - motor_wirebox_reach
    wirebox = block(cx - motor_wirebox_width / 2, cx + motor_wirebox_width / 2,
                    face_y + motor_ear_thickness, face_y + motor_body_length - 1.0,
                    zb, cz)
    return body.union(ears).union(boss).union(shaft).union(wirebox)


def dummy_motor_nuts():
    """Nakrętki M3 uszu silnika w szczelinie przed ścianą silnika."""
    nuts = None
    for sx in (-1, 1):
        n = cyl_y(screw_axis_x + sx * motor_ear_spacing / 2, motor_body_z,
                  wall_y0 - 2.4, wall_y0, 6.4)
        nuts = n if nuts is None else nuts.union(n)
    return nuts


def dummy_arduino():
    def b2g(x0, x1, y0, y1, z0, z1):
        # Układ płytki (x od krawędzi USB-C, y od listwy zasilania) -> montażowy.
        return block(y0 - arduino_width / 2, y1 - arduino_width / 2,
                     board_front - x1, board_front - x0, z0, z1)

    zb, zt = board_bottom_z, board_top_z
    board = b2g(0, arduino_length, 0, arduino_width, zb, zt)
    board = board.union(b2g(17.29, 65.02, arduino_width - 3.8,
                            arduino_width - 1.3, zt, zt + arduino_header_height))
    board = board.union(b2g(26.42, 65.02, 1.3, 3.8, zt,
                            zt + arduino_header_height))
    board = board.union(b2g(-1.9, 12.6, jack_center_y - 4.5,
                            jack_center_y + 4.5, zt, zt + 11.0))
    board = board.union(b2g(-0.5, 7.0, usb_c_center_y - 4.5,
                            usb_c_center_y + 4.5, zt, zt + 3.2))
    for hx, hy in arduino_holes:
        board = board.cut(cyl_z(hy - arduino_width / 2, board_front - hx,
                                zb - 1, zt + 1, 3.2))
    return board


def dummy_uln():
    """ULN2003 pod pokrywą: PCB i strefa elementów z wtykami (pełny obrys)."""
    board = block(uln_x0, uln_x1, uln_y0, uln_y1, uln_board_z0, uln_board_z1)
    parts = block(uln_x0, uln_x1, uln_y0, uln_y1, uln_bottom, uln_board_z0)
    for px, py in uln_holes:
        board = board.cut(cyl_z(px, py, uln_board_z0 - 1, uln_board_z1 + 1, 3.2))
        parts = parts.cut(cyl_z(px, py, uln_bottom - 1, uln_board_z0 + 1, 7.0))
    return board.union(parts)


def dummy_ir_pcb(nuts=True):
    """Płytka IR z JST, wtykiem, D5 i odbiornikiem; nuts — nakrętki M2,5
    z przodu (v8; w v9 tam są łby śrub)."""
    def local_cyl(px, py, z0, z1, d):
        return cq.Workplane("XY", origin=(px, py, z0)).circle(d / 2).extrude(z1 - z0)

    t = pcb_thickness
    pcb = cq.Workplane("XY").box(pcb_length, pcb_width, t, centered=False)
    for px, py in pcb_holes:
        pcb = pcb.cut(local_cyl(px, py, -1, t + 1, ir_screw_hole))
    jst = block(0.0, 8.0, 3.9, 13.8, t, t + 5.0)
    plug = block(-plug_reach, 0.0, 4.0, 13.8, t + 0.3, t + 4.8)
    d5 = block(side_led_xy[0] - 3.2, side_led_xy[0], 8.09, 9.69, t, t + 1.1)
    receiver = local_cyl(*receiver_xy, t, t + ir_parts_height, receiver_diameter)
    body = pcb.union(jst).union(plug).union(d5).union(receiver)
    for px, py in pcb_holes if nuts else ():   # nakrętka nylonowa M2,5 (po przekątnej 5,8)
        body = body.union(local_cyl(px, py, t, t + ir_nut_height, 5.8))
    return pcb_frame(body)


def dummy_ir_screws():
    """Śruby M2,5: łby wewnątrz obudowy (tylko podgląd)."""
    out = None
    i2 = inner_width / 2
    for px, py in pcb_holes:
        _, y, z = pcb_point(px, py, 0.0)
        s = cyl_x(y, z, i2 - ir_screw_head_height, i2, ir_screw_head_diameter)
        out = s if out is None else out.union(s)
    return out


def dummy_ir_beam(length=185.0, diameter=2.0):
    """Oś świecenia D5 jako cienki walec (kontrola zasłonięcia)."""
    p = cq.Vector(*side_led_point()) + cq.Vector(*ir_ex) * 1.0
    return cq.Workplane().add(
        cq.Solid.makeCylinder(diameter / 2, length, p, cq.Vector(*ir_ex)))


def dummy_buck():
    """SBC-Buck02: PCB, zacisk, obrys elementów i luty (strona ściany)."""
    x0, x1 = buck_x0, buck_x1
    z0, z1 = buck_bottom_z, buck_top_z
    yc, ys = buck_pcb_y0, buck_pcb_y1
    body = block(x0, x1, yc, ys, z0, z1)
    tx0, tx1, ty0, ty1 = buck_terminal
    body = body.union(block(x1 - tx1, x1 - tx0, yc - buck_terminal_height, yc,
                            z0 + ty0, z0 + ty1))
    body = body.union(block(x0, x1 - 10.0, buck_face_y, yc, z0, z1))
    leads = block(x0, x1, ys, ys + buck_leads, z0, z1)
    for hx, hy in buck_holes:
        x, z = buck_point(hx, hy)
        # Wolne pole wokół otworu: słupek ze skosem i nakrętka M3.
        leads = leads.cut(boss_y(x, z, ys - 1, ys + 3, buck_post_diameter + 1.0,
                                 ys - 1))
        body = body.cut(cyl_y(x, z, buck_face_y - 1, yc, 7.0))
        body = body.cut(cyl_y(x, z, yc - 1, ys + 1, 3.2))
    return body.union(leads)


def dummy_buck_nuts():
    """Nakrętki M3 (po przekątnej 6,4 × 2,4) od strony elementów."""
    nuts = None
    for hx, hy in buck_holes:
        x, z = buck_point(hx, hy)
        n = cyl_y(x, z, buck_pcb_y0 - 2.4, buck_pcb_y0, 6.4)
        nuts = n if nuts is None else nuts.union(n)
    return nuts


def dummy_dc_jack():
    """Gniazdo DC przykręcane: kołnierz, gwint, nakrętka, korpus z lutówkami."""
    i2 = inner_width / 2
    y, z = dc_panel_y, dc_panel_z
    collar = cyl_x(y, z, -w2 - 3.0, -w2 - 0.05, dc_panel_collar)
    thread = cyl_x(y, z, -w2 - 0.05, -i2 + 4.0, dc_panel_hole - 0.4)
    nut = cyl_x(y, z, -i2 + 0.05, -i2 + 2.5, dc_panel_nut)
    body = cyl_x(y, z, -i2 + 2.5, -i2 + dc_panel_depth, 10.0)
    return collar.union(thread).union(nut).union(body)


def dummy_dupont():
    """Strefa wtyków Dupont z zagięciem przewodów nad listwami Arduino."""
    z0, z1 = board_top_z + arduino_header_height, dupont_zone_top
    right = block(*dupont_right_zone_x, *dupont_right_zone_y, z0, z1)
    left = block(*dupont_left_zone_x, *dupont_left_zone_y, z0, z1)
    return right.union(left)
