# Łoże testowe 28BYJ-48 i podstawka ULN2003

## Cel

Pionowa ścianka na stopie do prób stołowych silnika ([test_silnika_28byj48](../../test_silnika_28byj48/)).
Wał jest poziomo, na wysokości `shaft_height`. Później ustawimy go współosiowo ze śrubą prowadnicy.
Osobna podstawka trzyma płytkę ULN2003 obok łoża.

| Plik | Element |
|---|---|
| `lozko_silnika_28byj48.py` | ścianka + stopa + 4 żebra |
| `mocowanie_uln2003.py` | podstawka pod płytkę sterownika |

## Wymiary silnika (rysunek w `test_silnika_28byj48/`)

| Cecha | Wartość |
|---|---:|
| Puszka | Ø28 × 19 |
| Rozstaw otworów w uszach | 35 (Ø4,1, ucha R3,5) |
| Kołnierz wokół wału | Ø9 × 1,5 |
| Wał | Ø5, spłaszczenia 3 na ostatnich 6, długość 10 od czoła puszki |
| Mimośród wału | 8 od osi puszki, **po stronie przeciwnej do przewodów** |

Uwaga: w `new_ideas.md` jest zapis, że wał jest przesunięty „w stronę przewodów”. Rysunek producenta pokazuje odwrotnie.

## Założenia łoża (wartości domyślne)

| Parametr | Wartość | Uwagi |
|---|---:|---|
| `shaft_height` | 30 | oś wału nad spodem stopy; min. ok. 11 |
| `wire_box_up` | True | puszka nad wałem, przewody do góry |
| Ścianka | 54 × 4, góra 50 | otwór kołnierza Ø10 |
| Podtoczenie na sprzęgło | Ø20 × 1,5 | odsłania ok. 7,5 mm wału z przodu |
| Otwory uszu | Ø3,4 | M3 × 10, łeb z przodu, nakrętka za uchem |
| Stopa | 54 × 69 × 4 | 4 × Ø3,5 do deski lub blatu |
| Żebra | 4 szt. × 4 mm | 2 przed i 2 za ścianką, poza obrysem uszu |
| Znaczniki kąta | co 90° | rowki 0,6 mm wokół wału, odniesienie dla taśmy |

## Założenia podstawki ULN2003

| Parametr | Wartość | Uwagi |
|---|---:|---|
| Płytka | 35 × 32 × 1,6 | typowy moduł; **zmierz swój** |
| Otwory płytki | 2,5 od krawędzi | **niepotwierdzone — zmierz**; słupki podpierają płytkę także przy innym rozstawie |
| Luz kieszeni | 0,6 łącznie | 4 narożne kątowniki, krawędzie wolne dla złączy |
| Słupki | Ø6 × 5 | otwór pilotowy Ø2,6 pod wkręt M3 |
| Ucha montażowe | 2 × Ø3,5 | po krótkich bokach |

## Druk

Oba elementy drukuj tak, jak są w STL: stopą/podstawą na stole, bez podpór. PLA wystarczy na stół; PETG do pracy w terenie.

## Do sprawdzenia po wydruku

- [ ] Kołnierz wchodzi w otwór Ø10 bez luzu promieniowego, uszy przylegają płasko.
- [ ] Wał wystaje z przodu na tyle, że da się założyć znacznik/sprzęgło.
- [ ] Płytka ULN2003 wchodzi w kątowniki; zanotuj zmierzony rozstaw otworów: ___ × ___.
- [ ] Docelowa wysokość osi śruby prowadnicy: ___ mm → `shaft_height`.

## Historia zmian

- 2026-11-29 — pierwsza wersja testowa.
