# Uchwyt IR Adafruit 5990 — z boku prowadnicy, pod kątem 45°

## Cel

Stabilnie trzymać płytkę IR z boku prowadnicy, przed gripem a6000, skierowaną na czujnik IR aparatu. Docelowo podstawa przykręci się do wsuwanego elementu Arca. Na razie jest samodzielna: można ją przykręcić, docisnąć ściskiem albo przykleić taśmą dwustronną.

## Płytka (z pliku Eagle `.brd`, repozytorium adafruit/Adafruit-Infrared-IR-Remote-Transceiver)

| Cecha | Wartość |
|---|---:|
| Obrys | 25,4 × 17,78 × 1,6, narożniki R2,54 |
| Otwory M2,5 | (22,73; 2,92) i (22,86; 15,24) — tylko po stronie diod |
| Gniazdo JST PH | krawędź x = 0 |
| Dioda boczna | prawa krawędź, świeci w płaszczyźnie płytki |
| Dioda górna i odbiornik | świecą/odbierają prostopadle do płytki |

## Założenia (wartości domyślne)

Układ: Y = oś prowadnicy (obiektyw w +Y), X = w bok, Z = w górę.

| Parametr | Wartość | Uwagi |
|---|---:|---|
| `side` | prawa | strona gripu a6000 (zza aparatu); `lewa` = lustro |
| `face_angle` | 45° | przód płytki patrzy do tyłu i do środka (0° = prosto do tyłu) |
| `lateral_offset` | 30 | od środka otworów podstawy do osi płetwy |
| `pcb_center_height` | 45 | środek płytki nad spodem podstawy |
| Płetwa | 23,8 × 4 | pionowa, pełna wysokość; tylne trójkątne żebro 25 mm |
| Dystanse | 3 mm | 2 × Ø5,5 z otworem Ø2,2 (M2,5) + 2 podpórki przy JST |
| Podstawa | 5 mm | 2 × Ø3,4 co 16 mm wzdłuż X (pod przyszły element Arca) |
| Opaska przewodu | 2 szczeliny 1,8 × 4 | 8 mm pod płytką |

Płytka jest gniazdem JST w dół, więc przewód schodzi wzdłuż płetwy i można go przypiąć opaską. Dioda boczna świeci wtedy w górę; na aparat celują dioda górna i odbiornik.

## Montaż

- Płytka: 2 × wkręt M2,5 × 8 (przez płytkę, dystans i płetwę).
- Podstawa: 2 × M3 albo ścisk / taśma dwustronna do czasu wykonania elementu Arca.

## Druk

Podstawą na stole, bez podpór. Płetwa jest pionowa, dystanse są poziomymi walcami — drukują się bez podpór.

## Do sprawdzenia po próbie z aparatem

- [ ] Wysokość czujnika IR a6000 nad spodem podstawy: ___ → `pcb_center_height`.
- [ ] Odległość w bok od osi prowadnicy do gripu: ___ → `lateral_offset`.
- [ ] Kąt dający 10/10 zdjęć (patrz PLAN_SLIDERA.md, test 1): ___ → `face_angle`.
- [ ] Brak drgań płytki przy dotknięciu przewodu.

## Historia zmian

- 2026-11-29 — pierwsza wersja testowa, samodzielna podstawa.
