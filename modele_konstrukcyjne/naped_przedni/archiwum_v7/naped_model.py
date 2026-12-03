"""Wspólne parametry i bryły zespołu napędu przedniego (CadQuery).

Ten moduł niczego nie eksportuje. Skrypty `baza_napedu.py`,
`obudowa_elektroniki.py`, `uchwyt_ir_przedni.py` i `zlozenie_podglad.py`
importują stąd parametry i funkcje budujące, więc otwory i obrysy części
zawsze do siebie pasują. Parametry zmieniaj TYLKO tutaj.

Układ współrzędnych (montażowy, wspólny dla wszystkich części):
  Y — oś prowadnicy. Y = 0 to czoło przedniego końca prowadnicy (tu wychodzi
      śruba po zdjęciu korbki). Prowadnica leży w stronę −Y.
      Obiektyw aparatu patrzy w +Y, czyli nad napęd.
  X — w bok; +X = prawa strona patrząc zza aparatu (grip a6000).
  Z — w górę; Z = 0 to spód prowadnicy (płaszczyzna ściskana przez Arca).
"""

import math

import cadquery as cq


# ============================================================================
# Prowadnica Koolehaoda W-200 — wartości nominalne, ZMIERZ suwmiarką
# ============================================================================
rail_width = 38.0                 # przy spodzie, w najszerszym miejscu
rail_land_height = 1.9            # pionowy pas od spodu do początku skosu 45°
lip_cover = 2.0                   # ile skosu obejmuje warga (<= skos prowadnicy)
lip_top_thickness = 1.5
arca_fit = 0.4                    # luz łączny rowka; WPISZ wynik testera Arca
screw_axis_x = 0.0                # oś śruby względem środka prowadnicy — ZMIERZ
screw_axis_height = 19.0          # oś śruby nad spodem prowadnicy — ZMIERZ
screw_stub = 12.0                 # wystający czop śruby bez korbki — ZMIERZ (podgląd)
screw_diameter = 6.0              # średnica czopu — ZMIERZ (podgląd, dobór sprzęgła)

# ============================================================================
# Sprzęgło (kupne, elastyczne, np. 5 × 6 mm, Ø19 × 25)
# ============================================================================
coupler_diameter = 19.0
coupler_length = 25.0
coupler_space = 28.0              # od czoła prowadnicy do ściany silnika

# ============================================================================
# Silnik 28BYJ-48 (rysunek z test_silnika_28byj48/)
# ============================================================================
motor_body_diameter = 28.0
motor_body_length = 19.0
motor_shaft_offset = 8.0          # wałek przesunięty od osi korpusu, od strony
                                  # przeciwnej do puszki z przewodami
motor_ear_spacing = 35.0
motor_ear_radius = 3.5
motor_boss_diameter = 9.0
motor_boss_height = 1.5
motor_shaft_diameter = 5.0
motor_shaft_length = 10.0         # od czoła korpusu
motor_wirebox_width = 14.6
motor_wirebox_reach = 17.5        # od osi korpusu
motor_body_down = True            # True: korpus i puszka w dół, kabel prosto
                                  # do obudowy; False: silnik „wstaje” do góry

# ============================================================================
# Baza (druk: płyta na stole, rowek Arca do góry)
# ============================================================================
base_plate = 5.0
corner_radius = 3.0
end_stop_length = 3.0             # próg, o który opiera się czoło prowadnicy
end_stop_height = 6.0             # musi być < osi śruby − promień sprzęgła
motor_wall_thickness = 4.0
motor_wall_margin = 4.0           # ściana szersza od uszu silnika o tyle
motor_wall_top_margin = 3.5
motor_z_adjust = 1.5              # owalne otwory: regulacja wysokości ±
motor_boss_hole = 10.0
motor_ear_hole = 3.4              # M3
motor_window_clear = 1.5          # luz okna pod korpus silnika
gusset_thickness = 3.5
gusset_length = 14.0
lock_screw_y = -25.0              # śruba blokady Arca (M4) w lewej szczęce
lock_screw_hole = 4.4
lock_screw_z = 1.0                # dociska pionowy pas profilu
lock_nut_flats = 7.3              # M4 + luz
lock_nut_thickness = 3.5
lug_screw_hole = 3.4              # M3 baza ↔ obudowa

# ============================================================================
# Obudowa elektroniki (druk: dnem na stole, otwarta góra — przykrywa ją baza)
# ============================================================================
wall = 2.4
floor_thickness = 2.4
inner_height = 58.5               # nad dnem; min. ok. 52 (nakrętka gniazda DC
                                  # nad wtykami Dupont) — zapas na przewody
board_clear = 0.8                 # luz wokół płytki Arduino, na stronę
wire_corridor = 4.0               # korytarz na przewody wzdłuż boków Arduino
lug_width = 8.0                   # ucha śrub baza ↔ obudowa, na zewnątrz ścian
lug_length = 10.0
lug_flat = 6.0                    # pionowa część ucha, niżej skos 45°
lug_inset = 8.0                   # środek ucha od czoła/tyłu obudowy
lug_pilot = 2.6                   # M3 wkręcany w PLA (4,0 pod wtopkę M3)
lug_pilot_depth = 9.0
standoff_height = 5.0
standoff_diameter = 7.0
# Elektronika: śruby M3 stożkowe (DIN 965 / ISO 10642) od spodu dna,
# nakrętka nad płytką. Pogłębienie 90° drukuje się bez podpór (skos 45°).
standoff_hole = 3.4               # przelot M3 przez dno i słupek
csk_diameter = 6.6                # średnica pogłębienia przy spodzie dna
csk_recess = 0.3                  # łeb schowany pod płaszczyzną dna
arduino_peg_hole = 1              # indeks otworu przy listwie D8–D13: kołek
                                  # ustalający zamiast śruby (nakrętka nie
                                  # mieści się przy listwie); None = śruba
peg_diameter = 2.8
peg_height = 2.5                  # nad słupkiem (płytka 1,6 + zapas)

# Arduino UNO R4 WiFi (ABX00087): obrys i otwory jak UNO R3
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
# Strefa wtyków Dupont nad listwami Arduino (wyznacza minimalną głębokość)
dupont_top = 22.5                 # góra wtyku nad PCB Arduino
dupont_bend = 4.0                 # zagięcie przewodu nad wtykiem
dupont_right_x = (17.29, 65.02)   # listwa cyfrowa (D3 IR, D8–D11 ULN)
dupont_left_x = (26.42, 46.74)    # listwa zasilania (VIN, GND); A0–A5 wolne
                                  # — nad nimi przetwornica i jej przewody

# Przetwornica Joy-IT SBC-Buck02 (9–35 V → 5 V / 5 A) dla silnika i IR.
# Przykręcona wprost do lewej ściany (X−), wysoko, długim bokiem wzdłuż Y:
# od tylnej ściany do przodu, nad tylny koniec Arduino (nad listwę A0–A5,
# bez wtyków). Elementy do wnętrza (+X), krawędź z zaciskiem i dwoma
# otworami do przodu. Śruby M3 × 12 z łbem stożkowym od zewnątrz ściany,
# nakrętki od strony elementów (jak przy Arduino i ULN).
# Moduł lokalnie: x wzdłuż 46 od krawędzi z zaciskiem (zacisk z przodu),
# y wzdłuż 31 (od góry zdjęcia, widok od strony elementów).
buck_length = 46.0
buck_width = 31.0
buck_pcb = 1.6
buck_parts = 16.0                 # najwyższy element nad PCB (całość 19) — ZMIERZ
buck_leads = 2.0                  # końcówki THT po stronie lutów
buck_holes = [(3.9, 4.0), (3.9, 27.2), (40.4, 15.6)]   # Ø3,2, ze zdjęcia — ZMIERZ
buck_terminal = (0.9, 9.0, 7.3, 23.1)   # zacisk IN+ / GND / OUT: x0, x1, y0, y1
buck_terminal_height = 10.0
buck_rear_gap = 1.0               # tylna krawędź modułu ↔ tylna ściana
buck_top_gap = 4.0                # górna krawędź modułu ↔ spód bazy; łeb
                                  # tylnej śruby musi minąć ucho obudowy
buck_wire_gap = 11.0              # przed zaciskiem: przewody nad A0–A5
buck_post_height = 3.5            # słupki na ścianie pod stroną lutów
buck_post_diameter = 5.5          # od spodu skos 45° (druk bez podpór)
buck_clear = 1.5                  # min. odstęp modułu od Arduino i ULN

# Gniazdo DC 5,5/2,1 przykręcane (np. DC-022B, gwint ~M11 — ZMIERZ) w lewej
# ścianie (X−), wysoko. Zasila przetwornicę i VIN Arduino.
dc_panel_hole = 11.0
dc_panel_y = 30.0                 # środek w osi Y
dc_panel_below_top = 10.0         # środek pod górną krawędzią obudowy
dc_panel_nut = 16.0               # nakrętka po przekątnej (strefa wolna)
dc_panel_collar = 13.0            # kołnierz na zewnątrz ściany
dc_panel_depth = 20.0             # korpus z lutówkami za ścianą

# ULN2003 (typowo 35 × 32 mm; otwory ZMIERZ)
uln_length = 35.0                 # w osi X
uln_width = 32.0                  # w osi Y
uln_clear = 0.6
uln_hole_inset = 2.5
uln_gap = 5.0                     # odstęp od tylnej krawędzi Arduino
uln_rear_gap = 2.0
uln_side_gap = 4.0                # płytka ↔ prawa ściana: słupki ok. 3 mm od
                                  # ściany, lewa krawędź obok przetwornicy

# ============================================================================
# Uchwyt IR Adafruit 5990 (druk: stopka na stole)
# ============================================================================
pcb_length = 25.4                 # oś x płytki; JST przy x = 0
pcb_width = 17.78
pcb_thickness = 1.6
pcb_holes = [(22.733, 2.921), (22.86, 15.24)]   # M2,5, po stronie diod
pcb_rest_pads = [(2.0, 3.6), (2.0, 14.2)]
jst_center_y = 8.89
# Diody nadawcze (plik .brd Adafruit): D5 = LED_1206_SIDE przy krawędzi
# x = 25,4 (wcięcie), świeci w płaszczyźnie płytki w kierunku +x;
# D4 = 1206 górna (21,84; 8,89) i odbiornik (14,73; 8,89) — prostopadle.
side_led_xy = (24.892, 8.89)      # czoło D5 na krawędzi płytki
side_led_height = 0.55            # oś świecenia D5 nad przodem płytki
ir_beam_elevation = 30.0          # oś D5 (JST → D5) nad płaszczyzną prowadnicy
ir_yaw = 0.0                      # + obraca wiązkę na zewnątrz (+X), ±15°
ir_inner_x = 30.0                 # krawędź płytki y = 0 (bliżej prowadnicy)
ir_low_z = 10.0                   # tył płytki przy krawędzi JST nad Z = 0
ir_standoff = 3.0
ir_standoff_diameter = 5.0
ir_rest_pad_diameter = 3.5
# Płytka: 2 × śruba M2,5 od tyłu klina, łeb w gnieździe prostopadłym do osi
# śruby, nakrętka (najlepiej nylonowa — pole R7 2,85 mm od otworu) na przodzie.
ir_screw_hole = 2.8
ir_screw_head_diameter = 5.2      # DIN 912 Ø4,5 / ISO 7380 Ø4,7 + luz
ir_screw_length = 10.0
ir_screw_protrusion = 2.6         # nad przodem płytki: nakrętka 2 + 0,6
ir_seat_wall = 2.0                # materiał za gniazdem łba (od tyłu klina)
ir_wedge_margin = 2.0             # klin szerszy od płytki w bok
ir_wedge_front_margin = 2.0       # klin wystaje przed krawędź JST (wzdłuż płytki)
ir_wedge_rear_margin = 3.0        # min. zapas klina za krawędzią D5 (pod płytką)
ir_wedge_rear_gap = 0.5           # tył klina od początku ucha
ir_tab_thickness = 3.0
ir_tab_front_extra = 3.0          # stopka/ucho przed końcem wtyku JST
ir_wall_clearance = 2.0           # część stopki przed ścianą silnika: odstęp w X
ir_cable_hole = 7.0               # przepust kabla do obudowy (w bazie)
ir_cable_x = 23.0                 # środek przepustu nad wnętrzem obudowy
ir_groove_width = 7.0             # kanał kabla od spodu uchwytu
ir_groove_height = 4.5
ir_groove_front_wall = 2.0        # ścianka między kanałem a czołem klina
plug_reach = 5.0                  # wtyk JST PH wystaje poza krawędź płytki
plug_axis_height = 4.0            # oś wtyku nad tyłem płytki
ir_mount_pilot = 2.6              # 2 × M3 od spodu ucha bazy
ir_mount_pilot_depth = 8.0
ir_mount_hole = 3.4


# ============================================================================
# Wymiary pochodne — nie edytuj
# ============================================================================
slot_width = rail_width + arca_fit
slot_half = slot_width / 2
jaw_top = rail_land_height + lip_cover + lip_top_thickness

wall_y0 = coupler_space
wall_y1 = coupler_space + motor_wall_thickness
motor_body_y1 = wall_y1 + motor_body_length
y_front = motor_body_y1 + motor_window_clear + 3.0

inner_front = y_front - wall
board_front = inner_front - arduino_front_gap
board_rear = board_front - arduino_length
uln_front = board_rear - uln_gap
uln_rear = uln_front - (uln_width + uln_clear)
uln_center_y = (uln_front + uln_rear) / 2
uln_center_x = (arduino_width / 2 + board_clear + wire_corridor
                - uln_side_gap - uln_length / 2)
inner_rear = uln_rear - uln_rear_gap
y_rear = inner_rear - wall

inner_width = arduino_width + 2 * (board_clear + wire_corridor)
box_width = inner_width + 2 * wall
box_top = -base_plate
box_bottom = box_top - inner_height - floor_thickness
board_bottom_z = box_bottom + floor_thickness + standoff_height
board_top_z = board_bottom_z + arduino_thickness

body_sign = -1 if motor_body_down else 1
motor_body_z = screw_axis_height + body_sign * motor_shaft_offset
motor_wall_half = motor_ear_spacing / 2 + motor_ear_radius + motor_wall_margin
motor_wall_top = max(
    screw_axis_height + motor_boss_hole / 2,
    motor_body_z + motor_ear_radius,
) + motor_z_adjust + motor_wall_top_margin

lug_positions = [
    (sx * (box_width / 2 + lug_width / 2), ly)
    for sx in (-1, 1)
    for ly in (y_front - lug_inset, y_rear + lug_inset)
]

# IR. Płytka lokalnie: x = 25,4 (JST → D5), y = 17,78, z = normalna przodu,
# tył płytki na z = 0. Montażowo (przed ir_yaw):
#   x → (0, −cos el, sin el)  — oś D5, do tyłu i w górę, na aparat
#   y → (1, 0, 0)             — w bok, na zewnątrz
#   z → (0, sin el, cos el)   — przód płytki (D4, odbiornik) w górę i do przodu
_el = math.radians(ir_beam_elevation)
_c, _s = math.cos(_el), math.sin(_el)


def _ir_yz(x, z):
    """(Y, Z) punktu płytki (x, ·, z) względem dolnej krawędzi (JST)."""
    return (-x * _c + z * _s, x * _s + z * _c)


ir_tab_y0 = end_stop_length + 0.5
ir_tab_y1 = wall_y0 - 0.5         # stopka przy ścianie silnika (X < ir_tab_ext_x0)
ir_tab_ext_x0 = motor_wall_half + ir_wall_clearance   # dalej stopka idzie do przodu
ir_seat_z = pcb_thickness + ir_screw_protrusion - ir_screw_length
# Klin pod tyłem płytki: A = przód (przy JST), B = tył (pionowa ściana).
# Płytka tak daleko do przodu, żeby za D5 został zapas, a za gniazdem łba
# śruby ir_seat_wall materiału.
ir_wedge_y0 = ir_tab_y0 + ir_wedge_rear_gap
_seat_back = _ir_yz(max(x for x, _ in pcb_holes) + ir_screw_head_diameter / 2,
                    ir_seat_z)[0] - ir_seat_wall
ir_low_y = ir_wedge_y0 - min(
    _ir_yz(pcb_length + ir_wedge_rear_margin, -ir_standoff)[0], _seat_back)
_A = _ir_yz(-ir_wedge_front_margin, -ir_standoff)
_xb = (ir_low_y - ir_wedge_y0 - ir_standoff * _s) / _c
ir_wedge_a = (ir_low_y + _A[0], ir_low_z + _A[1])
ir_wedge_b = (ir_wedge_y0, ir_low_z + _ir_yz(_xb, -ir_standoff)[1])
ir_wedge_y1 = ir_wedge_a[0]
ir_wedge_x0 = ir_inner_x - ir_wedge_margin
ir_wedge_x1 = ir_inner_x + pcb_width + ir_wedge_margin
ir_pivot = (ir_inner_x + pcb_width / 2, (ir_wedge_y0 + ir_wedge_y1) / 2)

# Kabel: wtyk JST wychodzi do przodu i w dół, zawraca pod czoło klina,
# biegnie kanałem od spodu uchwytu (dno kanału = góra bazy) do przepustu.
ir_jst_x = ir_inner_x + jst_center_y
# Przepust i żebro nad kanałem muszą zostać przed ścianą silnika.
ir_cable_y = min(ir_wedge_y1 - ir_groove_front_wall - ir_groove_width / 2,
                 ir_tab_y1 - ir_groove_width / 2 - 2.0)
_P = _ir_yz(-plug_reach, plug_axis_height)
ir_plug_end = (ir_jst_x, ir_low_y + _P[0], ir_low_z + _P[1])
_plug_low = ir_low_z + _ir_yz(-plug_reach, pcb_thickness)[1]

ir_tab_x0 = ir_cable_x - ir_cable_hole / 2 - 2.5
ir_tab_x1 = ir_wedge_x1
ir_tab_front = max(ir_wedge_y1, ir_plug_end[1]) + ir_tab_front_extra
# Tylna śruba między gniazdami łbów M2,5, przednia na zewnątrz kanału.
ir_mount_points = [
    (ir_jst_x, ir_wedge_y0 + 3.0),
    (ir_wedge_x1 - 3.5, ir_cable_y),
]

# Przetwornica na lewej ścianie (X−): x modułu → −Y (zacisk z przodu),
# y → +Z, elementy w +X. ULN2003 za Arduino, obok modułu w stronę X+.
dupont_zone_top = board_top_z + dupont_top + dupont_bend
floor_top = box_bottom + floor_thickness
buck_pcb_x = -inner_width / 2 + buck_post_height          # strona lutów
buck_face_x = buck_pcb_x + buck_pcb + buck_parts          # czoło elementów
buck_rear_y = inner_rear + buck_rear_gap
buck_front_y = buck_rear_y + buck_length                  # krawędź z zaciskiem
buck_top_z = box_top - buck_top_gap
buck_bottom_z = buck_top_z - buck_width                   # krawędź y = 0
dc_panel_z = box_top - dc_panel_below_top
# Spód ucha obudowy przy zewnętrznym licu ściany (skos 45° ucha).
lug_wall_bottom = box_top - lug_flat - lug_width


def buck_point(x, y):
    """Punkt modułu przetwornicy (x, y) -> montażowy (Y, Z).

    Elementy patrzą w +X, zacisk (x = 0) z przodu; obrót właściwy względem
    widoku od strony elementów (x w prawo, y w dół zdjęcia).
    """
    return (buck_front_y - x, buck_bottom_z + y)


assert end_stop_height < screw_axis_height - coupler_diameter / 2 - 1, (
    "Próg końcowy zahacza o sprzęgło"
)
assert ir_wedge_x0 >= ir_tab_ext_x0, "Klin IR zahacza o ścianę silnika"
_front_lug_y = max(ly for _, ly in lug_positions)
assert ir_tab_front < _front_lug_y - 4.0, (
    "Stopka IR zasłania śrubę ucha obudowy — zmniejsz ir_tab_front_extra"
)
_hy = [y for _, y in pcb_holes]
assert (ir_inner_x + min(_hy) - ir_screw_head_diameter / 2 - ir_wedge_x0 >= 1.5
        and ir_wedge_x1 - ir_inner_x - max(_hy) - ir_screw_head_diameter / 2
        >= 1.5), "Gniazdo łba śruby płytki za blisko boku klina"
assert ir_seat_z < -ir_standoff - 1.5, "Za krótka śruba płytki IR"
assert ir_wedge_a[1] >= ir_groove_height + 1.5, (
    "Czoło klina za niskie nad kanałem kabla — zwiększ ir_low_z"
)
assert _plug_low >= ir_tab_thickness + 1.5, "Wtyk JST zahacza o ucho uchwytu"
assert ir_cable_x + ir_cable_hole / 2 < inner_width / 2 - 0.5, (
    "Przepust kabla IR wypada poza wnętrze obudowy"
)
assert ir_cable_y + ir_cable_hole / 2 < wall_y0, "Przepust IR pod ścianą silnika"
assert all(mx - 3.0 > box_width / 2 for mx, _ in ir_mount_points), (
    "Łby śrub IR pod ścianą obudowy"
)
_gy0 = ir_cable_y - ir_groove_width / 2
assert ir_mount_points[0][1] + ir_mount_pilot / 2 + 1.5 < _gy0, (
    "Śruba IR przecina kanał kabla"
)
assert all(abs(ir_mount_points[0][0] - ir_inner_x - y)
           > ir_mount_pilot / 2 + ir_screw_head_diameter / 2 + 1.0
           for y in _hy), "Tylna śruba IR przecina gniazdo łba śruby płytki"
assert (ir_mount_points[1][0] - ir_mount_pilot / 2 - 1.5
        > ir_jst_x + ir_groove_width / 2), "Śruba IR przecina kanał kabla"
assert y_rear < lock_screw_y - lock_nut_flats and lock_screw_y < 0
assert dupont_zone_top <= box_top - 2.0, (
    "Wtyki Dupont pod bazą — zwiększ inner_height"
)
assert buck_top_gap >= 1.0 and buck_rear_gap >= 0.5, (
    "Przetwornica dotyka bazy lub tylnej ściany"
)
assert buck_post_height >= buck_leads + 1.0, "Za niskie słupki przetwornicy"
assert buck_bottom_z >= board_top_z + arduino_header_height + buck_clear, (
    "Przetwornica zahacza o listwę A0–A5 Arduino — zmniejsz buck_top_gap "
    "lub zwiększ inner_height"
)
assert buck_front_y + buck_wire_gap <= board_front - dupont_left_x[1], (
    "Przewody przetwornicy na wtykach VIN/GND — zmniejsz buck_wire_gap"
)
assert buck_face_x + buck_clear <= uln_center_x - uln_length / 2, (
    "Przetwornica nad ULN2003 — zmniejsz uln_side_gap lub poszerz obudowę"
)
assert (uln_center_x + uln_length / 2 - uln_hole_inset + standoff_diameter / 2
        <= inner_width / 2 - 1.0), (
    "Słupki ULN2003 przy prawej ścianie — zwiększ uln_side_gap"
)
assert csk_recess + (csk_diameter - standoff_hole) / 2 <= wall - 0.4, (
    "Pogłębienie śruby przetwornicy przebija ścianę"
)
# Łby śrub przetwornicy na zewnątrz lewej ściany: poza zaokrągleniem
# narożnika i pod uchem obudowy (miejsce na wkrętak).
for _hx, _hy in buck_holes:
    _y, _z = buck_point(_hx, _hy)
    assert _y - csk_diameter / 2 >= y_rear + corner_radius, (
        "Łeb śruby przetwornicy na narożniku obudowy"
    )
    for _lx, _ly in lug_positions:
        if _lx < 0 and abs(_y - _ly) < lug_length / 2 + csk_diameter / 2:
            assert _z + csk_diameter / 2 + 1.0 <= lug_wall_bottom, (
                "Łeb śruby przetwornicy pod uchem obudowy — zwiększ buck_top_gap"
            )
assert dc_panel_below_top - dc_panel_nut / 2 >= 1.0, (
    "Nakrętka gniazda DC zahacza o bazę"
)
assert dc_panel_y - dc_panel_nut / 2 > buck_front_y + buck_wire_gap, (
    "Gniazdo DC zahacza o przewody przetwornicy"
)
assert dc_panel_z - dc_panel_nut / 2 > dupont_zone_top + 1.0, (
    "Gniazdo DC nad wtykami Dupont"
)
assert dc_panel_y + dc_panel_collar / 2 < y_front - lug_inset - lug_length / 2, (
    "Kołnierz gniazda DC zahacza o ucho obudowy"
)
assert -inner_width / 2 + dc_panel_depth < -motor_wirebox_width / 2 - 2.0, (
    "Gniazdo DC zahacza o przewód silnika"
)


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


def boss_x(y, z, x0, x1, d, skirt_end):
    """Słupek wzdłuż X wystający ze ściany, od spodu skos 45° (łza ostrzem
    w dół) do skirt_end — drukuje się na pionowej ścianie bez podpór."""
    r = d / 2
    k = r / math.sqrt(2)
    skirt = (
        cq.Workplane("YZ", origin=(x0, 0, 0))
        .polyline([(y - k, z - k), (y, z - r * math.sqrt(2)), (y + k, z - k),
                   (y, z)]).close()
        .extrude(skirt_end - x0)
    )
    return cyl_x(y, z, x0, x1, d).union(skirt)


def slot_y(x, z, y0, y1, d, length):
    """Pionowy owal (długość w osi Z) przez ścianę prostopadłą do Y."""
    return (
        cq.Workplane("XZ", origin=(0, y1, 0)).center(x, z)
        .slot2D(length, d, 90).extrude(y1 - y0)
    )


def arca_slot_profile():
    """Przekrój żeńskiego rowka (X, Z); dno rowka na Z = 0."""
    land = rail_land_height
    top = land + lip_cover
    above = jaw_top + 1.0
    inner = slot_half - lip_cover
    return [
        (-slot_half, 0.0), (slot_half, 0.0), (slot_half, land), (inner, top),
        (inner, above), (-inner, above), (-inner, top), (-slot_half, land),
    ]


def _yaw(shape):
    return shape.rotate(
        (ir_pivot[0], ir_pivot[1], 0), (ir_pivot[0], ir_pivot[1], 1), ir_yaw
    )


def pcb_frame(shape):
    """Układ płytki IR -> montażowy (opis osi przy wymiarach pochodnych)."""
    shape = shape.rotate((0, 0, 0), (0, 0, 1), -90.0)
    shape = shape.rotate((0, 0, 0), (1, 0, 0), -ir_beam_elevation)
    return _yaw(shape.translate((ir_inner_x, ir_low_y, ir_low_z)))


def _yaw_vec(v):
    yaw = math.radians(ir_yaw)
    return (v[0] * math.cos(yaw) - v[1] * math.sin(yaw),
            v[0] * math.sin(yaw) + v[1] * math.cos(yaw), v[2])


def pcb_point(x, y, z):
    """Punkt z układu płytki IR -> montażowy (to samo co pcb_frame)."""
    dy, dz = _ir_yz(x, z)
    d = _yaw_vec((ir_inner_x + y - ir_pivot[0], ir_low_y + dy - ir_pivot[1], 0))
    return (ir_pivot[0] + d[0], ir_pivot[1] + d[1], ir_low_z + dz)


def ir_beam():
    """Jednostkowa oś świecenia D5 (po obrocie ir_yaw)."""
    return _yaw_vec((0.0, -_c, _s))


def side_led_point():
    """Czoło diody bocznej D5 w układzie montażowym."""
    return pcb_point(side_led_xy[0], side_led_xy[1],
                     pcb_thickness + side_led_height)


# ============================================================================
# Część 1: baza napędu
# ============================================================================
def build_base():
    w2 = box_width / 2
    base = block(-w2, w2, y_rear, y_front, -base_plate, 0.0, corner_radius)

    for lx, ly in lug_positions:
        sx = 1 if lx > 0 else -1
        x_in, x_out = sx * (w2 - 3.0), sx * (w2 + lug_width)
        base = base.union(block(min(x_in, x_out), max(x_in, x_out),
                                ly - lug_length / 2, ly + lug_length / 2,
                                -base_plate, 0.0, 2.0))
    base = base.union(block(w2 - 3.0, ir_tab_x1 + 1.0, ir_tab_y0, ir_tab_front,
                            -base_plate, 0.0, 2.0))

    jaws = block(-w2, w2, y_rear, 0.0, 0.0, jaw_top)
    jaws = jaws.edges("|Y and >Z").chamfer(0.8)
    base = base.union(jaws)
    base = base.union(block(-w2, w2, 0.0, end_stop_length, 0.0, end_stop_height))

    base = base.union(block(-motor_wall_half, motor_wall_half, wall_y0, wall_y1,
                            -base_plate, motor_wall_top))
    g_top = motor_wall_top - 6.0
    for sx in (-1, 1):
        x0 = motor_wall_half - gusset_thickness if sx > 0 else -motor_wall_half
        gusset = (
            cq.Workplane("YZ", origin=(x0, 0, 0))
            .polyline([
                (wall_y1 - 0.1, 0.0),
                (wall_y1 + gusset_length, 0.0),
                (wall_y1 - 0.1, g_top),
            ])
            .close()
            .extrude(gusset_thickness)
        )
        base = base.union(gusset)

    # Rowek Arca od tyłu bazy do progu (otwarty od tyłu — wsuwanie).
    slot = (
        cq.Workplane("XZ")
        .polyline(arca_slot_profile()).close()
        .extrude(-y_rear + 1.0)
    )
    base = base.cut(slot)

    # Blokada Arca: M4 w lewej szczęce, nakrętka w kieszeni od góry.
    base = base.cut(cyl_x(lock_screw_y, lock_screw_z, -w2 - 1.0,
                          -slot_half + 1.0, lock_screw_hole))
    nut_corner = lock_nut_flats / math.cos(math.radians(30))
    nut_x = -(slot_half + w2) / 2
    base = base.cut(block(
        nut_x - lock_nut_thickness / 2, nut_x + lock_nut_thickness / 2,
        lock_screw_y - lock_nut_flats / 2, lock_screw_y + lock_nut_flats / 2,
        lock_screw_z - nut_corner / 2 - 0.2, jaw_top + 1.0,
    ))

    # Ściana silnika: owal na tuleję/wałek i owalne otwory uszu.
    base = base.cut(slot_y(screw_axis_x, screw_axis_height,
                           wall_y0 - 0.1, wall_y1 + 0.1, motor_boss_hole,
                           motor_boss_hole + 2 * motor_z_adjust))
    for sx in (-1, 1):
        base = base.cut(slot_y(screw_axis_x + sx * motor_ear_spacing / 2,
                               motor_body_z, wall_y0 - 0.1, wall_y1 + 0.1,
                               motor_ear_hole,
                               motor_ear_hole + 2 * motor_z_adjust))

    if motor_body_down:
        r = motor_body_diameter / 2 + motor_window_clear
        base = base.cut(block(screw_axis_x - r, screw_axis_x + r,
                              wall_y1, motor_body_y1 + motor_window_clear,
                              -base_plate - 1.0, 1.0))
    else:
        base = base.cut(cyl_z(screw_axis_x, wall_y1 + motor_body_length / 2,
                              -base_plate - 1.0, 1.0, 8.0))

    for lx, ly in lug_positions:
        base = base.cut(cyl_z(lx, ly, -base_plate - 1.0, 1.0, lug_screw_hole))
    base = base.cut(cyl_z(ir_cable_x, ir_cable_y, -base_plate - 1.0, 1.0,
                          ir_cable_hole))
    for mx, my in ir_mount_points:
        base = base.cut(cyl_z(mx, my, -base_plate - 1.0, 1.0, ir_mount_hole))
    return base


# ============================================================================
# Część 2: obudowa elektroniki
# ============================================================================
def build_box():
    w2 = box_width / 2
    i2 = inner_width / 2
    box = block(-w2, w2, y_rear, y_front, box_bottom, box_top, corner_radius)
    box = box.cut(block(-i2, i2, inner_rear, inner_front,
                        box_bottom + floor_thickness, box_top + 1.0,
                        corner_radius - wall + 0.4))

    for lx, ly in lug_positions:
        sx = 1 if lx > 0 else -1
        pts = [
            (w2 - 1.0, box_top),
            (w2 + lug_width, box_top),
            (w2 + lug_width, box_top - lug_flat),
            (w2 - 1.0, box_top - lug_flat - lug_width - 1.0),
        ]
        lug = (
            cq.Workplane("XZ", origin=(0, ly + lug_length / 2, 0))
            .polyline([(sx * x, z) for x, z in pts]).close()
            .extrude(lug_length)
        )
        box = box.union(lug)
        box = box.cut(cyl_z(lx, ly, box_top - lug_pilot_depth, box_top + 1.0,
                            lug_pilot))

    posts = [(hy - arduino_width / 2, board_front - hx) for hx, hy in arduino_holes]
    for sx in (-1, 1):
        for sy in (-1, 1):
            posts.append((uln_center_x + sx * (uln_length / 2 - uln_hole_inset),
                          uln_center_y + sy * (uln_width / 2 - uln_hole_inset)))
    post_top = floor_top + standoff_height
    csk_r = csk_diameter / 2
    for i, (px, py) in enumerate(posts):
        box = box.union(cyl_z(px, py, floor_top - 0.1, post_top,
                              standoff_diameter))
        if i == arduino_peg_hole:
            box = box.union(cyl_z(px, py, post_top - 0.1, post_top + peg_height,
                                  peg_diameter).faces(">Z").chamfer(0.4))
            continue
        box = box.cut(cyl_z(px, py, box_bottom - 1.0, post_top + 0.1,
                            standoff_hole))
        box = box.cut(cyl_z(px, py, box_bottom - 1.0, box_bottom + csk_recess,
                            csk_diameter))
        # Stożek 90°: promień maleje o 1 mm na 1 mm wysokości.
        cone = cq.Solid.makeCone(csk_r, 1.0, csk_r - 1.0,
                                 cq.Vector(px, py, box_bottom + csk_recess),
                                 cq.Vector(0, 0, 1))
        box = box.cut(cq.Workplane().add(cone))

    def front_opening(x, z, w, h):
        tool = block(x - w / 2, x + w / 2, inner_front - 0.5, y_front + 1.0,
                     z - h / 2, z + h / 2)
        return tool.edges("|Y").fillet(min(2.0, min(w, h) / 2 - 0.5))

    box = box.cut(front_opening(usb_c_center_y - arduino_width / 2,
                                board_top_z + 1.6, *usb_opening))
    box = box.cut(front_opening(jack_center_y - arduino_width / 2,
                                board_top_z + jack_center_above_board,
                                *jack_opening))

    # Przetwornica na lewej ścianie: słupki ze skosem od spodu, przelot M3
    # i pogłębienie stożkowe 90° od zewnątrz (łeb schowany w ścianie).
    for hx, hy in buck_holes:
        y, z = buck_point(hx, hy)
        box = box.union(boss_x(y, z, -i2 - 0.5, buck_pcb_x, buck_post_diameter,
                               buck_pcb_x - 1.0))
    for hx, hy in buck_holes:
        y, z = buck_point(hx, hy)
        box = box.cut(cyl_x(y, z, -w2 - 1.0, buck_pcb_x + 0.1, standoff_hole))
        box = box.cut(cyl_x(y, z, -w2 - 1.0, -w2 + csk_recess, csk_diameter))
        cone = cq.Solid.makeCone(csk_r, 1.0, csk_r - 1.0,
                                 cq.Vector(-w2 + csk_recess, y, z),
                                 cq.Vector(1, 0, 0))
        box = box.cut(cq.Workplane().add(cone))

    box = box.cut(cyl_x(dc_panel_y, dc_panel_z, -w2 - 1.0, -i2 + 0.5,
                        dc_panel_hole))
    return box


# ============================================================================
# Część 3: uchwyt IR
# ============================================================================
def _local_cyl(px, py, z0, z1, d):
    return cq.Workplane("XY", origin=(px, py, z0)).circle(d / 2).extrude(z1 - z0)


def build_ir_holder():
    tab = block(ir_tab_x0, ir_tab_x1, ir_tab_y0, ir_tab_y1, 0.0,
                ir_tab_thickness, 2.0).union(
        block(ir_tab_ext_x0, ir_tab_x1, ir_tab_y0, ir_tab_front, 0.0,
              ir_tab_thickness, 2.0))

    a, b = ir_wedge_a, ir_wedge_b
    wedge = (
        cq.Workplane("YZ", origin=(ir_wedge_x0, 0, 0))
        .polyline([a, b, (b[0], 0.0), (a[0], 0.0)]).close()
        .extrude(ir_wedge_x1 - ir_wedge_x0)
    )

    supports = None
    for px, py in pcb_holes:
        s = _local_cyl(px, py, -ir_standoff - 1.0, 0.0, ir_standoff_diameter)
        supports = s if supports is None else supports.union(s)
    for px, py in pcb_rest_pads:
        supports = supports.union(
            _local_cyl(px, py, -ir_standoff - 1.0, 0.0, ir_rest_pad_diameter))

    # Żebro nad kanałem kabla między klinem a przepustem w bazie.
    gw2 = ir_groove_width / 2
    rib = block(ir_tab_x0, ir_wedge_x0 + 1.0,
                ir_cable_y - gw2 - 2.0, ir_cable_y + gw2 + 2.0,
                0.0, ir_groove_height + 2.0, 1.0)
    holder = tab.union(rib).union(_yaw(wedge)).union(pcb_frame(supports))

    # Śruby płytki od tyłu: przelot + gniazdo łba z płaskim dnem
    # prostopadłym do osi śruby; gniazdo wychodzi tyłem/spodem klina.
    for px, py in pcb_holes:
        holder = holder.cut(pcb_frame(
            _local_cyl(px, py, ir_seat_z - 0.1, 0.1, ir_screw_hole)
            .union(_local_cyl(px, py, ir_seat_z - 40.0, ir_seat_z,
                              ir_screw_head_diameter))))

    # Kanał od spodu: wzdłuż X do przepustu + odnoga do czoła klina pod JST.
    groove = block(ir_cable_x - gw2, ir_jst_x + gw2,
                   ir_cable_y - gw2, ir_cable_y + gw2,
                   -1.0, ir_groove_height)
    spur = block(ir_jst_x - gw2, ir_jst_x + gw2,
                 ir_cable_y, ir_wedge_y1 + 4.0, -1.0, ir_groove_height)
    holder = holder.cut(groove).cut(_yaw(spur))
    for mx, my in ir_mount_points:
        holder = holder.cut(cyl_z(mx, my, -1.0, ir_mount_pilot_depth,
                                  ir_mount_pilot))
    return holder


# ============================================================================
# Atrapy do podglądu złożenia (nie drukować)
# ============================================================================
def dummy_rail(length=200.0):
    h = rail_width / 2
    land = rail_land_height
    neck = h - 3.0
    pts = [
        (-h, 0.0), (h, 0.0), (h, land), (neck, land + 3.0), (neck, land + 6.0),
        (h, land + 9.0), (h, 38.0), (-h, 38.0), (-h, land + 9.0),
        (-neck, land + 6.0), (-neck, land + 3.0), (-h, land),
    ]
    return cq.Workplane("XZ").polyline(pts).close().extrude(length)


def dummy_screw():
    return cyl_y(screw_axis_x, screw_axis_height, 0.0, screw_stub, screw_diameter)


def dummy_coupler():
    y1 = wall_y0 - 0.5
    return cyl_y(screw_axis_x, screw_axis_height, y1 - coupler_length, y1,
                 coupler_diameter)


def dummy_motor():
    cx, cz = screw_axis_x, motor_body_z
    body = cyl_y(cx, cz, wall_y1, motor_body_y1, motor_body_diameter)
    ears = (
        cq.Workplane("XZ", origin=(0, wall_y1 + 1.0, 0)).center(cx, cz)
        .slot2D(motor_ear_spacing + 2 * motor_ear_radius, 2 * motor_ear_radius)
        .extrude(1.0)
    )
    boss = cyl_y(cx, screw_axis_height, wall_y1 - motor_boss_height, wall_y1,
                 motor_boss_diameter)
    shaft = cyl_y(cx, screw_axis_height, wall_y1 - motor_shaft_length,
                  wall_y1 - motor_boss_height, motor_shaft_diameter)
    zb = cz - body_sign * motor_wirebox_reach
    wirebox = block(cx - motor_wirebox_width / 2, cx + motor_wirebox_width / 2,
                    wall_y1 + 1.0, motor_body_y1 - 1.0, min(cz, zb), max(cz, zb))
    return body.union(ears).union(boss).union(shaft).union(wirebox)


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
    z0 = box_bottom + floor_thickness + standoff_height
    cx = uln_center_x
    board = block(cx - uln_length / 2, cx + uln_length / 2,
                  uln_center_y - uln_width / 2, uln_center_y + uln_width / 2,
                  z0, z0 + 1.6)
    return board.union(block(cx - 10, cx + 10, uln_center_y - 8,
                             uln_center_y + 8, z0 + 1.6, z0 + 9.0))


def dummy_ir_pcb():
    pcb = cq.Workplane("XY").box(pcb_length, pcb_width, pcb_thickness,
                                 centered=False)
    t = pcb_thickness
    jst = block(0.0, 8.0, 3.9, 13.8, t, t + 5.0)
    plug = block(-plug_reach, 0.0, 4.0, 13.8, t + 0.3, t + 4.8)
    d5 = block(side_led_xy[0] - 3.2, side_led_xy[0], 8.09, 9.69, t, t + 1.1)
    body = pcb.union(jst).union(plug).union(d5)
    for px, py in pcb_holes:        # nakrętka M2,5 (po przekątnej 5,8)
        body = body.union(_local_cyl(px, py, t, t + 2.0, 5.8))
    return pcb_frame(body)


def dummy_buck():
    """SBC-Buck02: PCB, zacisk, obrys elementów i luty (strona ściany)."""
    y0, y1 = buck_rear_y, buck_front_y
    z0, z1 = buck_bottom_z, buck_top_z
    xp, xc = buck_pcb_x, buck_pcb_x + buck_pcb
    body = block(xp, xc, y0, y1, z0, z1)
    tx0, tx1, ty0, ty1 = buck_terminal
    body = body.union(block(xc, xc + buck_terminal_height,
                            buck_front_y - tx1, buck_front_y - tx0,
                            buck_bottom_z + ty0, buck_bottom_z + ty1))
    body = body.union(block(xc, buck_face_x, y0, buck_front_y - 10.0, z0, z1))
    leads = block(xp - buck_leads, xp, y0, y1, z0, z1)
    for hx, hy in buck_holes:
        y, z = buck_point(hx, hy)
        # Wolne pole wokół otworu: słupek ze skosem i nakrętka M3.
        leads = leads.cut(boss_x(y, z, xp - 3, xp + 1, buck_post_diameter + 1.0,
                                 xp + 1))
        body = body.cut(cyl_x(y, z, xc, buck_face_x + 1, 7.0))
        body = body.cut(cyl_x(y, z, xp - 1, xc + 1, 3.2))
    return body.union(leads)


def dummy_buck_nuts():
    """Nakrętki M3 (po przekątnej 6,4 × 2,4) od strony elementów."""
    nuts = None
    for hx, hy in buck_holes:
        y, z = buck_point(hx, hy)
        n = cyl_x(y, z, buck_pcb_x + buck_pcb, buck_pcb_x + buck_pcb + 2.4, 6.4)
        nuts = n if nuts is None else nuts.union(n)
    return nuts


def dummy_dc_jack():
    """Gniazdo DC przykręcane: kołnierz, gwint, nakrętka, korpus z lutówkami."""
    w2, i2 = box_width / 2, inner_width / 2
    y, z = dc_panel_y, dc_panel_z
    collar = cyl_x(y, z, -w2 - 3.0, -w2 - 0.05, dc_panel_collar)
    thread = cyl_x(y, z, -w2 - 0.05, -i2 + 4.0, dc_panel_hole - 0.4)
    nut = cyl_x(y, z, -i2 + 0.05, -i2 + 2.5, dc_panel_nut)
    body = cyl_x(y, z, -i2 + 2.5, -i2 + dc_panel_depth, 10.0)
    return collar.union(thread).union(nut).union(body)


def dummy_dupont():
    """Strefa wtyków Dupont z zagięciem przewodów nad listwami Arduino."""
    z0, z1 = board_top_z + arduino_header_height, dupont_zone_top
    zones = []
    for (bx0, bx1), by0, by1 in ((dupont_right_x, arduino_width - 3.8,
                                  arduino_width - 1.3),
                                 (dupont_left_x, 1.3, 3.8)):
        zones.append(block(by0 - 1.0 - arduino_width / 2,
                           by1 + 1.0 - arduino_width / 2,
                           board_front - bx1, board_front - bx0, z0, z1))
    return zones[0].union(zones[1])
