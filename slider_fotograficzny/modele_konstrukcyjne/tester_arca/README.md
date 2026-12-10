# Tester pasowania Arca-Swiss (element żeński)

## Cel

Dobrać szerokość rowka elementu wsuwanego na profil Arca prowadnicy Koolehaoda W-200, zanim powstaną właściwe mocowania. Wynik trafi do łoża silnika i uchwytu IR.

## Profil Arca (wartości nominalne)

Nie ma normy; producenci mieszczą się w 38,0–38,75 mm ([KapyCAD](https://kapycad.com/en/academy/standards/arca-swiss)). Jaskółczy ogon jest najszerszy przy spodzie. Nad krótkim pionowym pasem skosy 45° zwężają go ku górze.

| Parametr | Wartość | Uwagi |
|---|---:|---|
| `rail_width` | 38,0 | przy spodzie — **zmierz W-200** |
| `rail_land_height` | 1,9 | pionowy pas — **zmierz** |
| `lip_cover` | 2,0 | ile skosu obejmuje warga; **≤ wysokość skosu prowadnicy** |
| Kąt skosu | 45° | stały w tym modelu |

## Kupony

Jeden wydruk: 5 kuponów o długości 12 mm. Szerokość rowka = `rail_width + luz`, wygrawerowana na górnym czole.

| Luz | 0,0 | 0,2 | 0,4 | 0,6 | 0,8 |
|---|---:|---:|---:|---:|---:|
| Rowek | 38,0 | 38,2 | 38,4 | 38,6 | 38,8 |

Druk na stojąco (profil na stole) daje najdokładniejszy przekrój i skosy bez nawisów. Podcięcie 0,3 × 0,4 mm przy stole kompensuje „stopę słonia”. Ten sam materiał i ustawienia stosuj potem do właściwych elementów.

## Procedura

1. Zmierz suwmiarką W-200 i wpisz wartości poniżej. Jeśli szerokość różni się od 38,0, popraw `rail_width` i wydrukuj serię ponownie.
2. Wsuwaj kupony od końca prowadnicy, od najszerszego.
3. Wybierz najwęższy, który przesuwa się na całej długości bez siły i bez wyczuwalnego luzu (kołysania).

## Wyniki

| Data | Materiał / drukarka | Szer. W-200 | Pas | Wys. skosu | Wybrany rowek | Uwagi |
|---|---|---:|---:|---:|---:|---|
| | | | | | | |

## Historia zmian

- 2026-11-29 — pierwsza seria, wartości nominalne.
