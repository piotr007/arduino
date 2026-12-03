# Śruby do montażu napędu przedniego — v8

Zestaw na jeden kompletny napęd W-200, bez zapasu: **15 śrub, 4 wkręty do PLA i 15 nakrętek**. Uchwyt IR z v7 nie istnieje — płytka IR jest przykręcona wprost do prawej ściany obudowy.

## Lista zakupowa według rodzaju śruby

| Śruba lub wkręt | Szt. | Nakrętki | Miejsce montażu |
|---|---:|---|---|
| Śruba M3 × 16, łeb stożkowy 90° (DIN 965 / ISO 10642) | 4 | 4 × M3 | ULN2003 do słupków pod płytą bazy, od góry płyty: płyta 5 + słupek 5 + PCB 1,6 + nakrętka 2,4 = 14. |
| Śruba M3 × 12, łeb stożkowy 90° (DIN 965 / ISO 10642) | 6 | 6 × M3 | Arduino UNO R4 WiFi (3) od spodu obudowy: dno 2,4 + słupek 5 + PCB 1,6 + nakrętka 2,4 = 11,4. SBC-Buck02 (3) od zewnątrz przedniej ściany: ściana 2,4 + słupek 3,5 + PCB 1,6 + nakrętka 2,4 = 9,9. Czwarty otwór Arduino przy D8–D13 zajmuje drukowany kołek. |
| Śruba M3 × 8 | 2 | 2 × M3 | Uszy silnika 28BYJ-48 do ściany bazy, przez otwory owalne; nakrętki w szczelinie przed ścianą (od strony sprzęgła). |
| Śruba M2,5 × 12, łeb walcowy (DIN 912) lub soczewkowy (ISO 7380) | 2 | 2 × M2,5 nylonowe (DIN 985, wys. 3,8) | Płytka IR Adafruit 5990 do tulei na prawej ścianie: łby w środku obudowy, nakrętki na przodzie płytki. Ściana 2,4 + tuleja 3 + PCB 1,6 + nakrętka 3,8 = 10,8. |
| Śruba M4 × 16–20 | 1 | 1 × M4 | Blokada Arca; nakrętka w kieszeni lewej szczęki. |
| Wkręt do PLA M3 × 12–14 | 4 | — | Od góry płyty bazy w cztery ucha obudowy; otwory pilotowe Ø2,6 × 9 mm. |
| **Razem** | **19** | **12 × M3, 2 × M2,5 nylonowe, 1 × M4** | |

Zakres długości oznacza wybór jednej długości, nie zakup obu. Wymiary są robocze: przed zakupem sprawdź zwłaszcza otwory ULN2003 i SBC-Buck02.

## Podział według montowanego elementu

To podział tego samego zestawu na montaż, nie dodatkowe sztuki do kupienia.

| Montowany element | Śruby lub wkręty | Nakrętki | Sposób mocowania |
|---|---|---|---|
| Silnik krokowy 28BYJ-48 | 2 × śruba M3 × 8 | 2 × M3 | Przez uszy silnika i owalne otwory w ścianie bazy (regulacja wysokości ±1,5 mm). |
| Sterownik silnika ULN2003 | 4 × śruba M3 × 16, łeb stożkowy 90° | 4 × M3 | Od góry płyty bazy, nakrętki od strony elementów. |
| Blokada Arca | 1 × śruba M4 × 16–20 | 1 × M4 | Nakrętka w kieszeni lewej szczęki. |
| Arduino UNO R4 WiFi | 3 × śruba M3 × 12, łeb stożkowy 90° | 3 × M3 | Od spodu obudowy; przy D8–D13 zamiast śruby jest kołek. |
| Przetwornica SBC-Buck02 | 3 × śruba M3 × 12, łeb stożkowy 90° | 3 × M3 | Od zewnątrz przedniej ściany, nakrętki od strony elementów. Najpierw przewody w zacisk. |
| Płytka IR Adafruit 5990 | 2 × śruba M2,5 × 12, łeb walcowy lub soczewkowy | 2 × M2,5 nylonowe | Łby w środku obudowy, nakrętki na płytce. |
| Obudowa elektroniki | 4 × wkręt do PLA M3 × 12–14 | — | Przez płytę bazy w cztery ucha obudowy. |

**Wariant z wtopkami:** zamiast 4 wkrętów do uszu obudowy użyj 4 śrub M3 i 4 wtopek M3. Ten wariant wymaga zmiany średnicy otworów w modelu pod wybraną wtopkę (nominalnie Ø4,0 mm); długość śruby dobierz do wtopki.

**Osprzęt kupowany z podzespołami:** zestawienie nie obejmuje nakrętki panelowej gniazda DC ani śrub mocujących sprzęgło do obu wałów. Przy zakupie sprawdź, czy są w komplecie; śruby sprzęgła zależą od wybranego modelu.
