"""Napęd v9, wariant 4b. Współrzędne montażowe w mm, jak w naped_model (v8)."""
import math

import cadquery as cq

import naped_model as m
from naped_model import block, cyl_x, cyl_y, cyl_z


wall = m.wall
left, right = -41.5, 33.5                    # lica wewnętrzne
xl, xr = left - wall, right + wall

# Silnik wpuszczony w ścianę (2026-12-04): uszy przykręcone od strony
# sprzęgła, korpus przechodzi przez wycięcie U otwarte w dół. Z pomiaru:
# przy wałkach wsuniętych do oporu czoło silnika jest 26 mm od czoła
# prowadnicy (tuleja 1,5 + sprzęgło 24,5), więc cały wałek ponad tuleją
# siedzi w sprzęgle. Rozstaw dokłada tylko luz osiowy sprzęgła.
coupler_play = 1.0              # luz osiowy sprzęgła łącznie (0,5 + 0,5)
motor_hole_clear = 0.5          # korpus ↔ wycięcie U, na stronę
motor_face_clear = 1.0          # czoło silnika ↔ strop uskoku obudowy (Y)
nut_flats, nut_height = 5.5, 2.4                 # nakrętki M3 uszu
nut_stop_clear = 0.25           # nakrętka ↔ uskok, który blokuje jej obrót

# Śruby montażowe (2026-12-05): wszędzie nylonowe, krzyżowe, łeb soczewkowy
# (DIN 7985 / ISO 7045), bez pogłębień stożkowych.
pan_head_m3 = (6.0, 2.4)        # średnica, wysokość łba M3
pan_head_m25 = (5.0, 2.0)
pan_recess = (6.6, 2.7)         # wybranie pod łeb M3 w płycie bazy
ear_screw_head = pan_head_m3
lock_hole, lock_nut_flats, lock_nut_thickness = 5.5, 8.3, 4.5   # M5 × 20; kieszeń nakrętki: 8,3 AF × 4,5
nut_pocket_flats = nut_flats + 0.2      # kieszeń nakrętki M3 w łączniku
nut_pocket_height = nut_height + 0.3
nut_corner = nut_pocket_flats / math.sqrt(3)
nut_skin = 2.8                  # materiał łącznika między licem a nakrętką

motor_face_y = m.motor_boss_height + m.coupler_length + coupler_play
wall_y0 = motor_face_y + m.motor_ear_thickness   # lico ściany od strony sprzęgła
wall_y1 = wall_y0 + m.motor_wall_thickness
motor_body_y1 = motor_face_y + m.motor_body_length
coupler_y0 = coupler_play / 2
coupler_y1 = coupler_y0 + m.coupler_length
shaft_tip_y = motor_face_y - m.motor_shaft_length
motor_hole_r = m.motor_body_diameter / 2 + motor_hole_clear
ear_x = m.motor_ear_spacing / 2
nut_stop_x = ear_x + nut_flats / 2 + nut_stop_clear
nut_stop_y1 = wall_y1 + nut_height + 0.6

rear, shoulder = 10.0, motor_face_y - motor_face_clear - wall
rear_in = rear + wall
ceiling, floor = -26.0, -108.0
bottom = floor - wall

# Warstwa tylna: lokalne x płytki od USB → +Z, lokalne y → +X.
ard_back = rear_in + 3.0
ard_face = ard_back + m.arduino_thickness
ard_x = right - 1.0 - m.arduino_width
ard_z = floor + 3.0
ard_holes = [(ard_x + y, ard_z + x) for x, y in m.arduino_holes]
usb_x, usb_y = ard_x + m.usb_c_center_y, ard_face + 1.6
plug_half = 1.27
digital_x, power_x = ard_x + 50.80, ard_x + 2.54
plug_end = ard_face + m.dupont_top + m.dupont_bend

# Warstwa przednia: obie płytki lutami do zdejmowanej pokrywy.
front_board_r = digital_x - plug_half - 2.0
uln_l, buck_l = front_board_r - m.uln_length, front_board_r - m.buck_length
wirebox_z = m.motor_body_z - m.motor_wirebox_reach
uln_top = wirebox_z - 5.5
uln_bot = uln_top - m.uln_width
buck_top = uln_bot - 3.0
buck_bot = buck_top - m.buck_width
front_face = 35.0 + m.buck_parts
front_back = front_face + m.buck_pcb
lid_in = front_back + m.buck_post_height
front = lid_in + wall
uln_holes = [(x, z) for x in (uln_l + m.uln_hole_inset, front_board_r - m.uln_hole_inset)
             for z in (uln_bot + m.uln_hole_inset, uln_top - m.uln_hole_inset)]
buck_holes = [(buck_l + x, buck_top - y) for x, y in m.buck_holes]

dc_y, dc_z = 44.0, -50.0
ir_dx = xr - m.w2
ir_cable_y, ir_cable_z = lid_in - 7.0, -35.0
neck_end = m.y_rear - m.lug_length       # koniec szyjki płyty bazy

# Obudowa boczna płytki IR (2026-12-05): tunel na korpusie. Ściana zewnętrzna
# i dno biegną od tylnego lica korpusu (przy druku leży na stole: bez skosów
# i podpór) do czoła pokrywy; dachem nad płytką jest płyta bazy. Za płytką
# płyta ma wycięcie, a tunel jest otwarty z tyłu: tędy świeci D5. W ścianie
# zewnętrznej okienko na odbiornik i dwa otwory na wkrętak: śruby M2,5
# wkręcane z zewnątrz (łby na płytce), nakrętki w gniazdach wewnątrz
# korpusu. Ściana jest pogrubiona i trzyma dwie śruby M3 do bazy (nakrętki
# wsuwane od środka tunelu przed nałożeniem bazy) — zamiast prawych
# łączników wewnątrz korpusu. Płytka IR bez zmian położenia.
ir_front_x = xr + m.ir_standoff + m.pcb_thickness       # przód płytki
ir_top_x = ir_front_x + m.ir_parts_height               # odbiornik, JST
ir_wall_x0 = ir_top_x + 0.5               # lico wewnętrzne ściany zewnętrznej
ir_screw_x = ir_wall_x0 + 3.0             # oś śrub M3 tunel ↔ baza
ir_wall_x1 = ir_screw_x + nut_corner + 1.2              # lico zewnętrzne
ir_floor_z = ir_cable_z - m.ir_cable_hole / 2 - 1.5    # lico wewnętrzne dna
ir_root_gusset = 6.0                      # klin 6 × 6 pod dnem przy ścianie korpusu
ir_roof_y0 = 27.0                         # dach nad płytką od Y (za D5)
ir_roof_z0 = 1.0                          # spód dachu nad narożnikiem płytki
ir_notch_x1 = ir_screw_x - pan_recess[0] / 2 - 1.2     # wycięcie płyty nad wiązką
ir_window_d = (6.0, 10.0)                 # okienko odbiornika: stożek do zewnątrz
ir_driver_hole = 6.0                      # otwór na wkrętak; łeb M2,5 przechodzi
ir_nut_pocket = (5.0 + 0.2, m.ir_nut_height + 0.3)     # gniazdo M2,5: rozwartość, głębokość
ir_nut_boss = 2 * (ir_nut_pocket[0] / math.sqrt(3) + 1.2)
ir_base_screws = [(ir_screw_x, neck_end + 6.0), (ir_screw_x, front - 5.0)]
_ir_rx = m.pcb_point(*m.receiver_xy, 0.0)


# Łączniki M3 z kieszenią na nakrętkę: osobne osie mocowania bazy (Z)
# i pokrywy (Y). Nakrętki bazy wsuwane od środka korpusu w X, pokrywy w Z
# (od strony z dala od narożnika). Po prawej bazę trzymają śruby w ścianie
# tunelu IR (ir_base_screws).
base_mounts = [(left + 3.5, shoulder + wall + 3.5), (left + 3.5, lid_in - 5)]
lid_mounts = [(x, z) for x in (left + 2.0, right - 2.0)
              for z in (-22.0, floor + 5.0)]
pad_half = 4.5
lid_pad_half_x = 3.95
pilot_depth = 8.5               # głębokość przelotu w łączniku

assert rear - (m.tripod_front_y + m.tripod_clamp_overhang) >= 5.0
assert ard_z + m.arduino_length < ceiling - wall
assert front_face - m.uln_parts >= ard_face + m.arduino_header_height + 3
assert buck_l - left >= 20 and buck_bot > floor
assert front_face - m.buck_parts >= ard_face + 11 + 3
assert front_back < lid_in and lid_in > motor_body_y1 + 3
assert plug_end < lid_in - pilot_depth
assert power_x + plug_half < uln_l and ard_z + 37.85 - plug_half > buck_top + 2
assert left + m.dc_panel_depth < uln_l

# Śruby i nakrętki montażowe
assert left + 3.5 - nut_corner - xl >= 2.0, "Kieszeń nakrętki bazy przy licu ściany"
assert xr - (right - 2.0 + nut_pocket_flats / 2) >= 1.4, "Kieszeń nakrętki pokrywy przy licu"
assert right - 2.0 - lid_pad_half_x >= front_board_r + 0.5, "Łącznik pokrywy przy płytkach"
assert nut_skin + nut_pocket_height + 1.0 <= pilot_depth
assert m.base_plate - pan_recess[1] >= 2.0, "Za cienka płyta pod łbem"
assert pan_recess[1] >= pan_head_m3[1] + 0.2
assert (m.lock_screw_z + lock_nut_flats / math.sqrt(3) + 0.2
        <= m.base_plate - 0.8), "Kieszeń nakrętki M5 przy górze płyty"
assert ((m.jaw_left_x - m.slot_half) / 2 + lock_nut_thickness / 2 + 1.0
        <= -m.slot_half), "Kieszeń nakrętki M5 przy rowku"
assert rear - pan_head_m3[1] - (m.tripod_front_y + m.tripod_clamp_overhang) >= 2.5, (
    "Łby śrub Arduino przy zacisku głowicy")

# Obudowa boczna IR
_d5 = m.side_led_point()
_ir_corners = [m.pcb_point(x, y, 0) for x in (0, m.pcb_length) for y in (0, m.pcb_width)]
_ir_wall_holes = [(m.pcb_point(px, py, 0)[1:], ir_driver_hole) for px, py in m.pcb_holes]
_ir_wall_holes.append(((_ir_rx[1], _ir_rx[2]), ir_window_d[1]))
assert ir_wall_x0 - ir_top_x >= 0.4, "Ściana tunelu na elementach płytki"
assert ir_wall_x0 - (ir_front_x + pan_head_m25[1]) >= 2.0, "Łeb M2,5 przy ścianie tunelu"
assert ir_driver_hole >= pan_head_m25[0] + 0.5, "Łeb M2,5 nie przejdzie przez otwór"
assert ir_window_d[0] >= m.receiver_diameter, "Okienko węższe niż odbiornik"
assert ir_screw_x - m.lug_screw_hole / 2 - ir_wall_x0 >= 1.2, "Przelot M3 przy licu tunelu"
assert ir_notch_x1 - _d5[0] - ir_dx >= 3.5, "Wycięcie płyty przy osi D5"
assert ir_wall_x0 - ir_notch_x1 >= 0.0
assert min(z for _, _, z in _ir_corners) - ir_floor_z >= 10.0, "Za mało miejsca na kabel JST"
assert ir_cable_z - m.ir_cable_hole / 2 - ir_floor_z >= 1.0, "Przepust kabla przy dnie tunelu"
assert 0 < ir_root_gusset < ir_wall_x0 - xr, "Klin poza połączeniem dna tunelu z korpusem"
assert ir_roof_z0 - max(z for _, _, z in _ir_corners) >= 0.8, "Dach tunelu na narożniku płytki"
assert ir_roof_y0 <= m.pcb_point(m.pcb_length, 0, 0)[1] - 3.0, "Dach nie kryje narożnika"
assert (math.degrees(math.atan2(ir_roof_z0 - _d5[2], _d5[1] - ir_roof_y0))
        >= m.ir_beam_elevation + 40.0), "Dach w stożku wiązki D5"
for _x, _y in ir_base_screws:
    for (_hy, _hz), _d in _ir_wall_holes:
        assert (abs(_y - _hy) - _d / 2 - nut_pocket_flats / 2 >= 1.5
                or _hz + _d / 2 <= -pilot_depth - 1.0), "Śruba M3 przy otworze ściany"
assert ir_base_screws[0][1] - pan_recess[0] / 2 - neck_end >= 1.5, "Łeb M3 przy końcu płyty"
assert ir_base_screws[0][1] - nut_pocket_flats / 2 - rear >= 3.0, "Kieszeń M3 przy tyle tunelu"
assert front - ir_base_screws[1][1] - nut_pocket_flats / 2 >= 2.0, "Kieszeń M3 przy czole"
assert right - ir_nut_pocket[1] - (m.motor_wall_half + 2.0) >= 0.0, "Gniazdo M2,5 przy ścianie silnika"
assert (m.ir_screw_length - (wall + m.ir_standoff + m.pcb_thickness)
        >= m.ir_nut_height + 0.5), "Śruba M2,5 nie przejdzie przez nakrętkę"
for (_hy, _hz), _d in _ir_wall_holes[:-1]:
    assert (math.dist((_hy, _hz), (_ir_rx[1], _ir_rx[2]))
            >= (ir_window_d[1] + _d) / 2 + 1.5), "Okienko przy otworze na wkrętak"

# Silnik i sprzęgło
assert coupler_y0 >= 0.4, "Sprzęgło trze o czoło prowadnicy"
assert motor_face_y - m.motor_boss_height - coupler_y1 >= 0.4, "Sprzęgło trze o tuleję"
assert shaft_tip_y - m.screw_stub >= 1.0, "Wałek silnika dotyka czopu śruby"
assert m.motor_body_z + m.motor_z_adjust + motor_hole_r <= -0.5, "Wycięcie U w płycie"
assert motor_hole_r >= m.motor_wirebox_width / 2 + 0.5, "Puszka przewodów w wycięciu U"
assert ear_x - m.motor_ear_hole / 2 - motor_hole_r >= 1.0, "Cienki mostek przy uchu"
assert ear_x - nut_flats / math.sqrt(3) >= m.motor_body_diameter / 2 + 0.2, (
    "Nakrętka ucha przy korpusie silnika")
assert nut_stop_x < m.motor_wall_half - m.gusset_thickness, "Uskok nakrętki w żebrze"
assert m.motor_body_z - m.motor_ear_radius - m.motor_z_adjust >= (
    m.motor_wall_bottom + 2.0), "Ucho poza nogą ściany"
assert ear_x + ear_screw_head[0] / 2 <= m.motor_wall_half, "Łeb ucha przy ścianie korpusu"
assert m.motor_body_z - m.motor_z_adjust - ear_screw_head[0] / 2 >= ceiling + 1.0
assert (math.hypot(ear_x, m.motor_body_z - m.screw_axis_z) - m.motor_z_adjust
        - ear_screw_head[0] / 2 - m.coupler_diameter / 2 >= 1.0), "Łeb ucha przy sprzęgle"
assert m.screw_axis_z + m.coupler_diameter / 2 <= m.coupler_relief - 0.5


def add_motor_mount(base):
    """Ściana silnika v9: dwie nogi z owalami uszu, między nimi wycięcie U
    otwarte w dół, przez które przechodzi korpus (wsuwany od dołu). Po stronie
    korpusu uskoki przy nakrętkach blokują ich obrót."""
    half, z0 = m.motor_wall_half, m.motor_wall_bottom
    base = base.union(block(-half, half, wall_y0, wall_y1, z0, 0.1))
    for sx in (-1, 1):
        x0, x1 = sorted((sx * nut_stop_x, sx * half))
        base = base.union(block(x0, x1, wall_y1 - 0.1, nut_stop_y1, z0, 0.1))
    base = m.add_gussets(base, wall_y1)

    # Rowek nad sprzęgłem w spodzie płyty, aż do czoła silnika.
    base = base.cut(block(-m.coupler_relief_half, m.coupler_relief_half,
                          0.5, wall_y0, -1.0, m.coupler_relief))

    zc = m.motor_body_z + m.motor_z_adjust
    r = motor_hole_r
    base = base.cut(cyl_y(m.screw_axis_x, zc, wall_y0 - 0.1, wall_y1 + 0.1, 2 * r))
    base = base.cut(block(m.screw_axis_x - r, m.screw_axis_x + r,
                          wall_y0 - 0.1, wall_y1 + 0.1, z0 - 1.0, zc))
    for sx in (-1, 1):
        base = base.cut(m.slot_y(m.screw_axis_x + sx * ear_x, m.motor_body_z,
                                 wall_y0 - 0.1, wall_y1 + 0.1, m.motor_ear_hole,
                                 m.motor_ear_hole + 2 * m.motor_z_adjust))
    return base


def build_base():
    # Szyjka płyty i tylny obrys pochodzą z v8; poszerzenie nad obudową i nad
    # tunelem IR. Wycięcie nad wiązką D5: płyta nad płytką IR zaczyna się
    # od ir_roof_y0, nad ścianą zewnętrzną tunelu już od końca szyjki.
    outline = [(m.jaw_left_x, -m.clamp_length), (m.neck_half, -m.clamp_length),
               (m.neck_half, neck_end), (xr, neck_end), (xr, ir_roof_y0),
               (ir_notch_x1, ir_roof_y0), (ir_notch_x1, neck_end),
               (ir_wall_x1, neck_end), (ir_wall_x1, front),
               (xl, front), (xl, shoulder), (-xr, shoulder), (-xr, neck_end),
               (-m.neck_half, neck_end), (-m.neck_half, 0), (m.jaw_left_x, 0)]
    plate = cq.Workplane("XY").polyline(outline).close().extrude(m.base_plate)
    # Dach tunelu: spód podniesiony nad górnym narożnikiem płytki IR.
    plate = plate.edges("|Z").fillet(2).cut(
        block(xr, ir_wall_x0, ir_roof_y0 - 3, front + 1, -1, ir_roof_z0))
    base = m.add_arca_mount(plate, lock_hole, lock_nut_flats, lock_nut_thickness)
    base = add_motor_mount(base)
    for x, y in base_mounts + ir_base_screws:
        base = base.cut(cyl_z(x, y, -1, m.base_plate + 1, m.lug_screw_hole))
        base = base.cut(cyl_z(x, y, m.base_plate - pan_recess[1], m.base_plate + 1,
                              pan_recess[0]))
    return base


def base_nut_slot(x, y):
    """Kieszeń nakrętki łącznika bazy, wsuwanej od środka korpusu wzdłuż X."""
    s = 1 if x < 0 else -1
    x0, x1 = sorted((x - s * nut_corner, x + s * (pad_half + 1.0)))
    f = nut_pocket_flats / 2
    return block(x0, x1, y - f, y + f, -nut_skin - nut_pocket_height, -nut_skin)


def lid_nut_slot(x, z):
    """Kieszeń nakrętki łącznika pokrywy, wsuwanej w Z od strony środka."""
    s = 1 if z < (ceiling + floor) / 2 else -1   # dolne: od góry, górne: od dołu
    z0, z1 = sorted((z - s * nut_corner, z + s * (pad_half + 1.0)))
    f = nut_pocket_flats / 2
    return block(x - f, x + f, lid_in - nut_skin - nut_pocket_height,
                 lid_in - nut_skin, z0, z1)


def ir_tunnel():
    """Ściany obudowy płytki IR (korpus): zewnętrzna, pogrubiona pod śruby M3
    do bazy, i dno z klinem u nasady — profil od tyłu korpusu do czoła pokrywy."""
    zb = ir_floor_z - wall
    pts = [(xr - 0.1, zb - ir_root_gusset), (xr, zb - ir_root_gusset),
           (xr + ir_root_gusset, zb), (ir_wall_x1, zb), (ir_wall_x1, 0), (ir_wall_x0, 0),
           (ir_wall_x0, ir_floor_z), (xr - 0.1, ir_floor_z)]
    return (cq.Workplane("XZ", origin=(0, front, 0)).polyline(pts).close()
            .extrude(front - rear).edges("|Y and >X").edges("<Z").fillet(3.0))


def ir_nut_slot(x, y):
    """Kieszeń nakrętki M3 śruby tunel ↔ baza, wsuwanej od środka tunelu w X."""
    f = nut_pocket_flats / 2
    return block(ir_wall_x0 - 1.0, x + nut_corner, y - f, y + f,
                 -nut_skin - nut_pocket_height, -nut_skin)


def hex_x(y, z, x0, x1, flats):
    """Sześciokąt wzdłuż X, płaskie boki prostopadłe do Y (w druku korpusu
    strop gniazda to krótki most)."""
    r = flats / math.sqrt(3)
    pts = [(y + r * math.cos(math.radians(a)), z + r * math.sin(math.radians(a)))
           for a in range(30, 360, 60)]
    return cq.Workplane("YZ", origin=(x0, 0, 0)).polyline(pts).close().extrude(x1 - x0)


def ir_window():
    """Okienko odbiornika IR w ścianie tunelu, rozszerzane na zewnątrz."""
    d0, d1 = ir_window_d
    x0, x1 = ir_wall_x0 - 0.1, ir_wall_x1 + 0.1
    return cq.Workplane().add(cq.Solid.makeCone(
        d0 / 2, d1 / 2, x1 - x0, cq.Vector(x0, _ir_rx[1], _ir_rx[2]), cq.Vector(1, 0, 0)))


def build_box():
    # Dolna część sięga pod sprzęgło; nad stropem boki zaczynają się dopiero
    # przy shoulder. U otwarte ku górze pozwala założyć obudowę od dołu.
    box = block(xl, xr, rear, lid_in, bottom, ceiling)
    box = box.union(block(xl, xr, shoulder, lid_in, ceiling, 0))
    box = box.cut(block(left, right, rear_in, lid_in + 1, floor, ceiling - wall))
    box = box.cut(block(left, right, shoulder + wall, lid_in + 1, floor, 1))
    box = box.cut(block(-m.motor_wall_half, m.motor_wall_half,
                        shoulder - 0.1, shoulder + wall + 0.1, ceiling, 1))

    for x, y in base_mounts:
        # Łącznik dochodzi do lica ściany, ale nie wystaje poza obrys.
        box = box.union(block(x - pad_half, x + pad_half, max(y - pad_half, shoulder),
                              y + pad_half, -pilot_depth - 1.5, 0))
    for x, y in base_mounts:
        box = box.cut(cyl_z(x, y, -pilot_depth, 1, m.lug_screw_hole))
        box = box.cut(base_nut_slot(x, y))
    for x, z in lid_mounts:
        box = box.union(block(x - lid_pad_half_x, x + lid_pad_half_x,
                              lid_in - pilot_depth - 1.5,
                              lid_in, z - pad_half, z + pad_half))
        box = box.cut(cyl_y(x, z, lid_in - pilot_depth, lid_in + 1, m.lug_screw_hole))
        box = box.cut(lid_nut_slot(x, z))

    for i, (x, z) in enumerate(ard_holes):
        box = box.union(cyl_y(x, z, rear_in - 0.1, ard_back, m.standoff_diameter))
        if i == m.arduino_peg_hole:               # brak miejsca na nakrętkę przy D8
            box = box.union(cyl_y(x, z, ard_back, ard_back + m.peg_height,
                                  m.peg_diameter).faces(">Y").chamfer(0.4))
        else:
            box = box.cut(cyl_y(x, z, rear - 1, ard_back + 1, m.standoff_hole))

    uw, uh = m.usb_opening
    box = box.cut(block(usb_x - uw/2, usb_x + uw/2, usb_y - uh/2, usb_y + uh/2,
                        bottom - 1, floor + 1, 1.0))
    box = box.cut(cyl_x(dc_y, dc_z, xl - 1, left + 1, m.dc_panel_hole))

    # Obudowa boczna IR: ściany tunelu (przy pokrywie tylko poza jej obrysem),
    # śruby M3 do bazy, okienko odbiornika.
    box = box.union(ir_tunnel()).cut(block(xl - 1, xr, lid_in, front + 1, bottom - 1, 1))
    for x, y in ir_base_screws:
        box = box.cut(cyl_z(x, y, -pilot_depth, 1, m.lug_screw_hole))
        box = box.cut(ir_nut_slot(x, y))
    box = box.cut(ir_window())
    # Słupki płytki okrągłe: korpus drukowany tyłem na stole, więc łza
    # (skos pod spodem przy druku dnem na stole) jest zbędna.
    for pts, d in ((m.pcb_holes, m.ir_standoff_diameter), (m.pcb_rest_pads, m.ir_rest_pad_diameter)):
        for px, py in pts:
            _, y, z = m.pcb_point(px, py, 0)
            box = box.union(cyl_x(y, z, xr - 0.2, xr + m.ir_standoff, d))
    depth = ir_nut_pocket[1]
    for px, py in m.pcb_holes:
        _, y, z = m.pcb_point(px, py, 0)
        # Śruba M2,5 wkręcana z zewnątrz przez otwór w ścianie tunelu;
        # nakrętka w gnieździe przy licu wewnętrznym, wsuwana od środka
        # (kanał przechodzi przez poprzeczny uskok).
        box = box.union(cyl_x(y, z, right - depth, right + 0.1, ir_nut_boss)
                        .cut(block(right - depth - 1, right + 1, y - 5, y + 5, 0, 5)))
        box = box.cut(hex_x(y, z, m.motor_wall_half - 1, right, ir_nut_pocket[0]))
        box = box.cut(cyl_x(y, z, right - 1, xr + m.ir_standoff + 1, m.ir_screw_hole))
        box = box.cut(cyl_x(y, z, ir_wall_x0 - 1, ir_wall_x1 + 1, ir_driver_hole))
        r = ir_driver_hole / 2
        if z + r > -2.5:
            # Nad otworem zostałby mostek < 1 mm: otwieramy go do góry
            # (szczelinę zamyka płyta bazy); od +Y skos 45° — strop w druku.
            box = box.cut(cq.Workplane("YZ", origin=(ir_wall_x0 - 1, 0, 0))
                          .polyline([(y - r, z), (y + r, z), (y + r + 1 - z, 1), (y - r, 1)])
                          .close().extrude(ir_wall_x1 - ir_wall_x0 + 2))
    return box.cut(cyl_x(ir_cable_y, ir_cable_z, right - 1, xr + 1, m.ir_cable_hole))


def build_lid():
    lid = block(xl, xr, lid_in, front, bottom, 0)
    for x, z in uln_holes + buck_holes:
        lid = lid.union(cyl_y(x, z, front_back, lid_in + 0.1, m.buck_post_diameter))
        lid = lid.cut(cyl_y(x, z, front_back - 1, front + 1, m.standoff_hole))
    for x, z in lid_mounts:
        lid = lid.cut(cyl_y(x, z, lid_in - 1, front + 1, m.lug_screw_hole))
    return lid


# Te same fizyczne podzespoły co w v8: obracamy kompletne atrapy wraz ze
# złączami, otworami i obrysem lutów, zamiast przybliżać płytki od nowa.
def dummy_arduino():
    return (m.dummy_arduino().rotate((0, 0, 0), (1, 0, 0), -90)
            .translate((ard_x + m.arduino_width/2, ard_back - m.board_bottom_z,
                        ard_z + m.board_front)))


def dummy_uln():
    return (m.dummy_uln().rotate((0, 0, 0), (1, 0, 0), -90)
            .translate((uln_l - m.uln_x0, front_back - m.uln_board_z1,
                        uln_top + m.uln_y0)))


def place_buck(body):
    return (body.rotate((0, 0, 0), (0, 1, 0), 180)
            .translate((buck_l + m.buck_x1, front_face - m.buck_pcb_y0,
                        buck_top + m.buck_bottom_z)))


def dummy_dupont():
    def strip(x, z0, z1):
        return block(x - plug_half, x + plug_half, ard_face + m.arduino_header_height,
                     plug_end, ard_z + z0 - plug_half, ard_z + z1 + plug_half)
    return strip(digital_x, 33.80, 56.13).union(strip(power_x, 37.85, 45.47))


def buck_wire_space():
    _, _, t0, t1 = m.buck_terminal
    return block(left, buck_l, front_face - m.buck_terminal_height, front_face,
                 buck_top - t1, buck_top - t0)


def dummy_dc_jack():
    return m.dummy_dc_jack().translate((xl + m.w2, dc_y - m.dc_panel_y, dc_z - m.dc_panel_z))


def dummy_coupler():
    return m.dummy_coupler(coupler_y1)


def dummy_motor():
    return m.dummy_motor(motor_face_y)


def dummy_mount_screws():
    """Łby soczewkowe M3 (baza w wybraniu, Arduino z tyłu, pokrywa z przodu)
    i nakrętki M3 w kieszeniach łączników (jako walce Ø = rozwartość klucza)."""
    d, h = pan_head_m3
    base_screws = base_mounts + ir_base_screws
    parts = [cyl_z(x, y, m.base_plate - pan_recess[1], m.base_plate - pan_recess[1] + h, d)
             for x, y in base_screws]
    parts += [cyl_y(x, z, rear - h, rear, d)
              for i, (x, z) in enumerate(ard_holes) if i != m.arduino_peg_hole]
    parts += [cyl_y(x, z, front, front + h, d)
              for x, z in uln_holes + buck_holes + lid_mounts]
    parts += [cyl_z(x, y, -nut_skin - nut_height - 0.15, -nut_skin - 0.15, nut_flats)
              for x, y in base_screws]
    parts += [cyl_y(x, z, lid_in - nut_skin - nut_height - 0.15, lid_in - nut_skin - 0.15,
                    nut_flats) for x, z in lid_mounts]
    out = parts[0]
    for p in parts[1:]:
        out = out.union(p)
    return out


def dummy_lock_screw():
    """Blokada Arca M5 × 20 dociśnięta do jaskółki: łeb na zewnątrz lewej
    szczęki, nakrętka w kieszeni."""
    tip = -m.rail_width / 2 - 0.1
    y, z = m.lock_screw_y, m.lock_screw_z
    nut_x = (m.jaw_left_x - m.slot_half) / 2
    return (cyl_x(y, z, tip - 20.0, tip, 5.0)
            .union(cyl_x(y, z, tip - 20.0 - 3.9, tip - 20.0, 10.0))
            .union(cyl_x(y, z, nut_x - 2.0, nut_x + 2.0, 8.0)))


def dummy_ir_pcb():
    """Płytka IR na prawej ścianie (z przodu łby śrub, nie nakrętki)."""
    return m.dummy_ir_pcb(nuts=False).translate((ir_dx, 0, 0))


def dummy_ir_screws():
    """Śruby M2,5 × 12 wkręcane z zewnątrz: łby soczewkowe na przodzie płytki,
    trzpienie, nakrętki nylonowe w gniazdach wewnątrz korpusu (walce
    Ø = rozwartość klucza)."""
    d, h = pan_head_m25
    out = None
    for px, py in m.pcb_holes:
        _, y, z = m.pcb_point(px, py, 0.0)
        s = (cyl_x(y, z, ir_front_x, ir_front_x + h, d)
             .union(cyl_x(y, z, ir_front_x - m.ir_screw_length, ir_front_x, 2.5))
             .union(cyl_x(y, z, right - m.ir_nut_height, right, 5.0)))
        out = s if out is None else out.union(s)
    return out


def dummy_ir_beam():
    return m.dummy_ir_beam().translate((ir_dx, 0, 0))


def dummy_motor_screws():
    """Łby M3 uszu od strony sprzęgła, trzpienie w ścianie, nakrętki za ścianą
    (płaskim bokiem do uskoku). Trzpień pominięty w uchu atrapy (bez otworu)."""
    corner = nut_flats / math.sqrt(3)
    hexagon = [(corner * math.cos(math.radians(a)), corner * math.sin(math.radians(a)))
               for a in range(30, 360, 60)]
    head_d, head_h = ear_screw_head
    z = m.motor_body_z
    out = None
    for sx in (-1, 1):
        x = m.screw_axis_x + sx * ear_x
        nut = (cq.Workplane("XZ", origin=(0, wall_y1 + nut_height, 0))
               .polyline([(x + px, z + pz) for px, pz in hexagon]).close()
               .extrude(nut_height))
        s = (cyl_y(x, z, motor_face_y - head_h, motor_face_y, head_d)
             .union(cyl_y(x, z, wall_y0, wall_y1 + nut_height, 3.0))
             .union(nut))
        out = s if out is None else out.union(s)
    return out
