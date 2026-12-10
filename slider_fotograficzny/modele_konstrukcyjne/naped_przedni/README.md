# Napęd przedni v9 — wariant 4b „L” z prostymi wtykami

## Cel

Jeden zamknięty zespół na przednim końcu prowadnicy Koolehaoda W-200, od strony obiektywu:

- płyta-pokrywa wsuwana na jaskółkę Arca (górę prowadnicy), blokowana śrubą M5 (v8: M4),
- silnik 28BYJ-48 połączony sprzęgłem 5 × 4 mm z czopem śruby prowadnicy (przednią korbkę zdejmujemy),
- Arduino UNO R4 WiFi na tylnej ścianie obudowy, ULN2003 i przetwornica 5 V na zdejmowanej pokrywie **pod silnikiem**,
- nadajnik IR (Adafruit 5990) na zewnątrz prawej ściany obudowy, po stronie gripu aparatu.

Wysięg wynosi 58,5 mm zamiast 110 mm w v8. Nic nie wystaje ponad płytę (Z +5); dla przykładowego obiektywu 30 mm na APS-C szkic daje ok. 7 mm zapasu do dolnej krawędzi kadru. Inny obiektyw i pochylenie zestawu wymagają przymiarki.

Wymiary są domyślne i niezweryfikowane. Skorygujemy je po pomiarach i próbnych wydrukach (lista **ZMIERZ** niżej).

## Układ współrzędnych (wspólny dla wszystkich części)

Układ fizyczny, tak jak zestaw stoi na statywie:

- **Y** — oś prowadnicy. Y = 0 to czoło przedniego końca prowadnicy (tu wychodzi czop śruby). Prowadnica biegnie w −Y. Obiektyw patrzy w +Y, nad napędem.
- **X+** — prawo patrząc zza aparatu: grip i czujnik pilota a6000 i a7 II.
- **Z = 0** — górna płaszczyzna jaskółki Arca, na której leży płyta bazy. Korpus prowadnicy sięga do Z −14.

Aparat, prowadnica i napęd przesuwają się razem. Nieruchome są tylko płytka statywowa pod prowadnicą i głowica statywu. Kąt IR do aparatu jest więc stały i zależy tylko od modelu aparatu.

## Części

| Skrypt | STL | Opis | Orientacja druku |
|---|---|---|---|
| `baza_napedu.py` | `baza_napedu_v9_*.stl` | sprawdzone szczęki i palce oporowe; ściana z silnikiem wpuszczonym (wycięcie U, uszy od strony sprzęgła); krótsza płyta bez słupków ULN; płyta poszerzona nad tunelem IR (dach) z wycięciem nad wiązką D5 | górą płyty na stole |
| `obudowa_elektroniki.py` | `obudowa_elektroniki_v9_*.stl` | korpus ze słupkami Arduino z tyłu, USB-C w dnie, DC po lewej i IR po prawej w bocznym tunelu (gruba ściana z okienkiem odbiornika, otworami na wkrętak i 2 × M3 do bazy) | na płasko, tylną ścianą na stole |
| `pokrywa_elektroniki.py` | `pokrywa_elektroniki_v9_*.stl` | demontowana od przodu wraz z ULN2003 i SBC-Buck02 | zewnętrznym licem na stole, słupki do góry |
| `zlozenie_podglad.py` | — | podgląd całości z atrapami, kontrola kolizji, nasuwania korpusu w bazę i celowania IR | — |
| `naped_v9.py` | — | układ 4b i geometria trzech części; korzysta z mechaniki i wymiarów podzespołów `naped_model.py` (modelu odniesienia v8) | — |
| `szkice/widoki_v8.py` | `szkice/widoki_v8.png` | przekroje złożenia liczone z modelu | — |
| `szkice/widok_silnika_v9.py` | `szkice/widok_silnika_v9.png` | przekroje mocowania silnika v9 (wałek w sprzęgle, śruby i nakrętki uszu) | — |
| `szkice/widok_sruby_v9.py` | `szkice/widok_sruby_v9.png` | przekroje mocowań śrubowych v9 (kieszenie nakrętek, także w ścianie tunelu IR, wybrania łbów, blokada M5) | — |
| `szkice/widok_oslony_ir_v9.py` | `szkice/widok_oslony_ir_v9.png` | przekroje bocznej obudowy płytki IR v9 (tunel, okienko, otwory na wkrętak, śruby M2,5 i M3, wiązka D5) | — |
| `szkice/szkic_wariantu3.py` | `szkice/wariant3.png` | szkic wariantu 3 „siodło” (elektronika płasko na prowadnicy i po bokach), opisy po angielsku | — |
| `szkice/szkic_wariantu4.py` | `szkice/wariant4.png` | szkic wariantu 4 „L” (elektronika pionowo pod silnikiem, dwie warstwy płytek w poprzek prowadnicy), opisy po angielsku | — |
| `szkice/szkic_wariantu4b.py` | `szkice/wariant4b.png` | szkic wariantu 4b „L” z prostymi wtykami Dupont (obudowa +8 mm w lewo, płytki przesunięte), opisy po angielsku | — |

Wymiary obudowy i położenia płytek v9 zmieniaj w `naped_v9.py`. Po zmianie uruchom `zlozenie_podglad.py`; wykryta kolizja lub niepoprawna bryła przerywa sprawdzenie. Eksport zapisuje nowe datowane STL do `../stl/`.

```sh
cd modele_konstrukcyjne
PY=../../../cadquery_models/.venv/bin/python
$PY naped_przedni/baza_napedu.py
$PY naped_przedni/obudowa_elektroniki.py
$PY naped_przedni/pokrywa_elektroniki.py
$PY naped_przedni/zlozenie_podglad.py      # kolizje + kąty IR, bez STL
$PY naped_przedni/szkice/widoki_v8.py      # przekroje → szkice/widoki_v8.png
$PY naped_przedni/szkice/widok_silnika_v9.py # silnik v9 → szkice/widok_silnika_v9.png
$PY naped_przedni/szkice/widok_sruby_v9.py  # śruby v9 → szkice/widok_sruby_v9.png
$PY naped_przedni/szkice/widok_oslony_ir_v9.py # obudowa IR v9 → szkice/widok_oslony_ir_v9.png
$PY naped_przedni/szkice/szkic_wariantu3.py  # wariant 3 → szkice/wariant3.png
$PY naped_przedni/szkice/szkic_wariantu4.py  # wariant 4 → szkice/wariant4.png
$PY naped_przedni/szkice/szkic_wariantu4b.py # wariant 4b → szkice/wariant4b.png
```

Pliki v7 (z usuniętym uchwytem IR) są w `archiwum_v7/`.

## Rozmieszczenie i przymiarka v9

STL do pierwszej przymiarki (silnik wpuszczony, śruby nylonowe z nakrętkami, blokada M5 z kieszenią 8,3 × 4,5 mm, boczny tunel IR ze wzmocnioną nasadą; 2026-12-05): [baza](../stl/baza_napedu_v9_20261205_221031.stl), [korpus](../stl/obudowa_elektroniki_v9_20261205_223113.stl), [pokrywa](../stl/pokrywa_elektroniki_v9_20261205_160204.stl). Pozostałe poprzednie wersje: `obudowa_elektroniki_v9_20261205_221035.stl` (tunel bez wzmocnienia nasady), `baza_napedu_v9_20261205_210422.stl` i `obudowa_elektroniki_v9_20261205_210426.stl` (osłona IR z klinem, paskiem i podpartym żebrem), `baza_napedu_v9_20261205_202047.stl` i `obudowa_elektroniki_v9_20261205_202051.stl` (sam daszek i żebro), `baza_napedu_v9_20261205_160158.stl` i `obudowa_elektroniki_v9_20261205_161537.stl` (bez osłony IR), `*_v9_20261204_1806*.stl` (wkręty do PLA, M4), `*_v9_20261203_2157*.stl` (ściana silnika z v8).

![Wariant 4b — rozmieszczenie płytek](szkice/wariant4b.png)

Korpus ma 79,8 mm szerokości między zewnętrznymi licami (98,0 mm razem z tunelem IR; tyle samo ma płyta bazy). Poszerzenie o 8 mm jest tylko po lewej. Dno leży na Z −110,4; wysokość od góry płyty do dna wynosi 115,4 mm. Uskok pod sprzęgłem zaczyna się przy Y 10, a górna część boków przy Y 23,6 — śruby sprzęgła pozostają dostępne z boku.

**Silnik wpuszczony w ścianę** (2026-12-04): korpus przechodzi przez wycięcie U otwarte w dół (druk bez mostków), a uszy przykręca się do ściany od strony sprzęgła. Płaszczyzna uszu leży w Y 27 (tuleja 1,5 + sprzęgło 24,5 + luz 0,5 + 0,5). W sprzęgle jest 8 mm wałka silnika, czyli cały odcinek ponad tuleją, i 11,5 mm czopu śruby. Śruby M3 × 8 mają łby przy sprzęgle (ok. 5,7 mm odstępu). Nakrętki są za ścianą: uskoki przy nogach blokują ich obrót, a regulacja ±1,5 mm w Z pozostaje.

![Mocowanie silnika v9](szkice/widok_silnika_v9.png)

Arduino stoi elementami do przodu, USB-C w dół (otwór 13 × 8). Wtyki D3 i D8–D11 mijają prawe krawędzie przednich płytek w pasie szerokości 6,8 mm; wtyki zasilania są nad przetwornicą. Założenia do przymiarki: 22,5 mm od płytki Arduino do końca prostego wtyku + 4 mm na zgięcie; 20 mm od powierzchni ULN2003 łącznie z wtykami. Przy zacisku SBC-Buck02 po stronie dwóch otworów pozostaje 22,2 mm na wiązkę. Przepust IR Ø7 jest pod płytką w prawej ścianie; dioda D5 świeci pod kątem 27°.

**Obudowa boczna IR** (2026-12-05): zamiast niepełnej osłony (daszek, klin, pasek, żebro z podporą) płytka siedzi w prostym tunelu z boku korpusu, na całej jego długości (Y 10…58,5), z prostą ścianą zewnętrzną:
- **ściana zewnętrzna** X 46,6…54,1 (7,5 mm), 0,5 mm za najwyższymi elementami płytki (7,2 mm z PCB wg Mousera). Ma stożkowe okienko Ø6→10 nad odbiornikiem i dwa otwory Ø6 na wkrętak naprzeciw śrub M2,5. Nad górnym otworem zostałby mostek 0,8 mm, więc otwór jest otwarty do góry szczeliną; zamyka ją płyta bazy;
- **dno** na Z −40 (spód −42,4), zewnętrzna krawędź zaokrąglona R3. Przy ścianie korpusu od spodu biegnie ciągły klin 6 × 6 mm (`ir_root_gusset`), do Z −48,4: zwiększa wysokość styku z 2,4 do 8,4 mm, wzmacniając tunel przed przykręceniem bazy. Nie zabiera miejsca wewnątrz tunelu. Pod płytką jest ponad 10 mm na wtyk JST, a kabel wchodzi do korpusu przepustem Ø7;
- **dach** tworzy płyta bazy, poszerzona do X 54,1. Od Y 27 jej spód jest podniesiony do Z 1 nad górnym narożnikiem płytki, a dalej do tyłu płyta ma wycięcie X 35,9…45,1. Tył tunelu jest otwarty, więc wiązka D5 ma wolne pole do elewacji 76° (aparaty 22–32°).

Płytka i celowanie są bez zmian. Śruby M2,5 × 12 wkręca się z zewnątrz przez otwory Ø6 (łeb Ø5 przechodzi). Łby leżą na przodzie płytki, a nakrętki nylonowe siedzą w sześciokątnych gniazdach przy wewnętrznym licu prawej ściany, wsuwane od środka korpusu. Po prawej korpus łączą z bazą dwie M3 × 10 przez grubą ścianę tunelu (X 49,6, Y 17,6 i 53,5). Łby są w wybraniach płyty, nakrętki w kieszeniach wsuwanych od środka tunelu. Prawe łączniki wewnątrz korpusu (wcześniej scalone) zniknęły. Tuleje i podpórki płytki są okrągłe: „dziubek” był skosem łzy pod druk dnem na stole, zbędnym przy druku tylną ścianą. Złożenie jest bez kolizji, nasuwanie korpusu bez zaczepień, a dojście wkrętakiem i do kieszeni nakrętek wolne.

![Obudowa boczna IR v9](szkice/widok_oslony_ir_v9.png)

**Druk i montaż** ([śruby v9](SRUBY.md)):

1. Bazę i pokrywę drukuj płaskim licem na stole. Korpus drukuj na płasko, tylną ścianą na stole. Podpory potrzebne są tylko pod stropem uskoku (od stołu), pod spodami łączników bazy i pokrywy (każda ma co najmniej 10 mm miejsca) oraz krótkie mostki nad kieszeniami nakrętek. Tunel IR nie wymaga podpór: ściana, dno i klin u nasady rosną od stołu, a otwory Ø6, okienko i kieszenie nakrętek mają tylko krótkie stropy (szczelina nad górnym otworem kończy się skosem 45°). Na bazie poszerzenie płyty nad tunelem leży na stole.
2. Wsuń silnik od dołu w wycięcie U ściany (uszy od strony sprzęgła). Włóż 2 × M3 × 8 od strony sprzęgła, nakrętki wsuń od dołu między korpus a uskoki i wstępnie dokręć w środku owali. Załóż sprzęgło do oporu na wałek, wsuń bazę do oporu na jaskółkę (sprzęgło nasuwa się na czop) i zablokuj śrubą M5 × 20 (nakrętka w kieszeni lewej szczęki). Sprawdź współosiowość, dokręć uszy (krótki wkrętak kątowy PH1 — między czołem prowadnicy a łbem jest ok. 24 mm) i sprawdź, czy śruby sprzęgła dociskają spłaszczenie wałka.
3. Przed założeniem korpusu zamontuj gniazdo DC i Arduino (3 × M3 × 10 od tyłu + kołek przy D8). Wsuń nakrętki M2,5 w gniazda przy prawej ścianie (od środka korpusu), włóż płytkę IR do tunelu od góry (dach to płyta bazy), przełóż kabel JST przez przepust Ø7 i wkręć 2 × M2,5 × 12 z zewnątrz przez otwory Ø6. Wsuń nakrętki M3 w kieszenie dwóch lewych łączników (od środka korpusu), dwóch kieszeni w ścianie tunelu (od środka tunelu) i czterech łączników pokrywy (w pionie). Wepnij proste przewody. Nasuń korpus od dołu i przykręć czterema M3 × 10 od góry płyty (łby w wybraniach).
4. Na stole przykręć ULN i przetwornicę do przedniej pokrywy śrubami M3 × 12 od zewnątrz. Zacisk skieruj w lewo i okabluj go **przed zamknięciem**. Podłącz silnik i ULN, ułóż wiązkę poza słupkami; wsuń pokrywę od przodu i przykręć czterema M3 × 10 do nakrętek w łącznikach korpusu.
5. Bez zasilania sprawdź pełny przesuw i przechył przy głowicy z pokrętłami; na szkicu od tylnej ściany do zacisku jest tylko 5,5 mm, a od sprzęgła do góry zacisku 0,75 mm. Sprawdź też miejsce na kabel USB-C pod dnem i kadr używanego obiektywu.

**Zasilanie:** wejście 9–24 V z gniazda panelowego do IN+ przetwornicy i VIN Arduino; masy wspólne. Wyjście 5 V przetwornicy zasila ULN i IR, **nie** pin 5V Arduino. Gniazdo DC na samym Arduino pozostaje nieużywane.

<details>
<summary>Archiwum v8 — rozmieszczenie, osprzęt i montaż poprzedniej wersji (nie stosować do v9)</summary>

## Rozmieszczenie v8

![Przekroje v8](szkice/widoki_v8.png)

| Element | Położenie (domyślne) |
|---|---|
| Płyta bazy | Z 0…5; Y −60…110; nad szczękami X −30…24, przed prowadnicą X ±33,9 + ucha |
| Szczęki Arca | Y −60…0, w dół do Z −9; rowek 38,5 (38 + `arca_fit`), warga do Z −4,4 |
| Palce oporowe | Y 0…3, \|X\| 11,5…22, do Z −10 — opierają się o czoło prowadnicy po bokach sprzęgła |
| Oś śruby / sprzęgło | X 0, Z −9; sprzęgło Ø19 × 25 w Y 2,5…27,5 (odkryte między prowadnicą a obudową) |
| Ściana silnika | Y 28…32, X ±25, Z 0…−25,5; wzmocnienia po stronie silnika |
| Silnik 28BYJ-48 | Y 32…51, korpus **w dół** (środek Z −17), regulacja wysokości ±1,5 mm |
| ULN2003 | pod pokrywą, elementami w dół: X −7,5…27,5, Y 53…85, płytka Z −5…−6,6, elementy z wtykami do Z −26,6 |
| Obudowa | X ±33,9 (+ ucha), Y 21,6…110, Z 0…−63,6; wnętrze 62,9 × 83,6 × 61,2 |
| Arduino UNO R4 | na dnie, Y 36…104,6, płytka Z −56,2…−54,6, USB-C i DC do przodu (otwory w przedniej ścianie) |
| Strefa wtyków Dupont | nad listwami Arduino do Z −28,1: listwa cyfrowa (X+) i zasilania (X−) |
| SBC-Buck02 | pionowo na wewnętrznej stronie przedniej ściany: X −25,6…20,4, Z −33…−2, PCB Y 102,5…104,1, elementy w −Y, zacisk po prawej |
| Gniazdo DC (panelowe) | lewa ściana, Y 70, Z −10, otwór Ø11 |
| Płytka IR | na zewnątrz prawej ściany, tył płytki X 36,9, pochylona 27°; D5 w X 39, Y 29,3, Z −8,1; przepust kabla Ø7 w Y 62, Z −31 |
| Ucha obudowy | przednie na ścianach bocznych (Y 102), tylne wystają do tyłu (X ±29, Y 11,6…21,6) |

**Szczęki Arca od dołu.** Płyta leży na górnej płaszczyźnie jaskółki, a szczęki obejmują jej pionowy pas (1,9 mm) i wchodzą wargą 2 mm pod skos 45°. Pod wargą szczęki są odsunięte od korpusu prowadnicy, więc warga nie może oprzeć się o korpus (v7 miała wargę za głęboko i luz 0,4). Luz łączny rowka `arca_fit` = 0,5. Śruba blokady M4 w lewej szczęce (Y −25) dociska pionowy pas jaskółki, nakrętka siedzi w kieszeni otwartej od spodu szczęki. Bazę wsuwa się od przodu prowadnicy, aż palce oporowe oprą się o czoło prowadnicy.

**Silnik współosiowo ze śrubą.** Łożysko Ø9 jest 0,5 mm nad spodem profilu, więc oś śruby wypada na Z −9. Tuleja silnika siedzi w owalu Ø10 ściany, a uszy w owalach ±1,5 mm. Wałek 28BYJ-48 jest 8 mm od osi korpusu, więc korpus wisi pod osią (środek Z −17). Nakrętki uszu są w szczelinie 4 mm między tylną ścianą obudowy a ścianą silnika.

**Sprzęgło odkryte, obudowa przed prowadnicą.** Tylna ściana obudowy ma wycięcie U (|X| ≤ 11,5, dno Z −20), przez które przechodzi sprzęgło, a w spodzie płyty jest rowek 1,5 mm nad sprzęgłem. Śruby sprzęgła są dostępne od spodu między czołem prowadnicy a obudową. Pod sprzęgłem w skrajnym przednim położeniu jest zacisk głowicy statywu: domyślnie zostaje tylko **0,5 mm** luzu (ZMIERZ).

**ULN2003 pod pokrywą.** Moduł wisi na 4 słupkach płyty elementami w dół, przykręcony 4 × M3 stożkowymi od góry płyty (pogłębienie przy stole wydruku). Wtyki IN1–IN4 i silnika potrzebują ok. 20 mm pod płytką (`uln_parts`), dlatego obudowa jest ok. 5 mm głębsza niż w szkicu wariantu.

**Przetwornica na przedniej ścianie.** SBC-Buck02 stoi pionowo na 3 słupkach (Ø5,5 × 3,5, skos 45° od spodu), elementami do wnętrza. Śruby M3 × 12 stożkowe wkręca się od zewnątrz przedniej ściany, nakrętki są od strony elementów. Moduł jest nad strefą wtyków Dupont i obok otworów USB-C/DC Arduino (asserty).

**Arduino na dnie.** Słupki 5 mm, 3 × M3 × 12 stożkowe od spodu, nakrętki od góry; przy D8–D13 zamiast śruby kołek ustalający (`arduino_peg_hole`), bo tam nie mieści się nakrętka.

**Gniazdo DC w lewej ścianie (X−)**, z dala od IR. Nakrętka mieści się pod pokrywą nad wtykami Dupont, a korpus z lutówkami kończy się przed ULN2003.

**IR na prawej ścianie, dioda boczna D5 na aparat.** Płytka 5990 leży równolegle do prawej ściany, 3 mm od niej, na 2 tulejach M2,5 i 2 podpórkach przy JST (wszystkie ze skosem 45° od spodu). D5 świeci w płaszczyźnie płytki wzdłuż jej długiego boku, więc płytka jest obrócona w swojej płaszczyźnie o `ir_beam_elevation` = 27°: koniec z D5 z tyłu i u góry (górny narożnik ≈ Z 0), JST z przodu i nisko. Śruby M2,5 × 12 wkłada się od środka obudowy (łby w środku), nakrętki nylonowe są na przodzie płytki. Kabel JST wchodzi do obudowy przepustem Ø7 pod płytką.

## Kontrola celowania IR (wynik `zlozenie_podglad.py`)

Oś D5: (0; −0,89; 0,45), czyli 27° nad płaszczyzną prowadnicy, w stronę aparatu. Położenia czujników pilota są szacunkiem ze zdjęć (`camera_sensors`, ZMIERZ):

| Aparat | Czujnik (X, Y, Z) | Odległość | Elewacja kierunku | Odchyłka od osi D5 |
|---|---|---:|---:|---:|
| a6000 | 45, −152, 66 | 196 mm | 22,2° | 5,1° |
| a7 II | 52, −142, 97 | 201 mm | 31,5° | 5,8° |

Kąt 27° jest kompromisem między oboma aparatami. Wiązka biegnie w X ≈ 39, obok nosidła aparatu (±25) i nad prowadnicą; atrapa osi (Ø2 × 185 mm) nie zahacza o żadną bryłę. Jeśli test z `PLAN_SLIDERA.md` wypadnie słabo dla jednego aparatu, zmień `ir_beam_elevation` (a6000 ≈ 22°, a7 II ≈ 32°).

## Zasilanie i okablowanie

Źródło **9–24 V**, najlepiej 12 V (akumulator 3S albo powerbank USB-C PD z kablem-wyzwalaczem 12 V), wpinamy do gniazda DC w lewej ścianie. Dolna granica wynika z przetwornicy (9 V), górna z VIN Arduino R4 (24 V).

| Z | Do | Uwagi |
|---|---|---|
| gniazdo DC `+` | SBC-Buck02 IN+ i pin VIN Arduino | warto dać w szereg diodę Schottky (np. 1N5822) jako ochronę przed odwrotną polaryzacją |
| gniazdo DC `−` | SBC-Buck02 GND | |
| SBC-Buck02 OUT (5 V) | ULN2003 `+`, IR VIN | **nie łączyć** z pinem 5V Arduino |
| SBC-Buck02 GND | ULN2003 `−`, IR GND, GND Arduino | masy w jednym punkcie (np. złączka WAGO 221 lub lutowana gwiazda) |

Nie podłączaj jednocześnie zasilacza do gniazda panelowego i do gniazda DC Arduino w przedniej ścianie. Pin VIN może nie mieć zabezpieczenia przed odwrotną polaryzacją, więc przed pierwszym podłączeniem sprawdź polaryzację wtyku (zwykle środek `+`). Przy naszym obciążeniu (ok. 0,2 A silnik + impulsy IR ok. 0,4 A) przetwornica praktycznie się nie grzeje.

## Osprzęt

Osprzęt v8:

| Ilość | Element | Gdzie |
|---:|---|---|
| 1 | przetwornica Joy-IT SBC-Buck02 | zasilanie 5 V silnika i IR |
| 1 | gniazdo DC 5,5/2,1 panelowe, przykręcane (np. DC-022B, otwór Ø11) | lewa ściana obudowy |
| 1 | dioda Schottky 1N5822 (opcjonalnie), złączka WAGO 221 | ochrona polaryzacji, wspólna masa |
| 1 | sprzęgło elastyczne 5 × 4 mm, Ø ≤ 19, dł. ≤ 25 | silnik ↔ śruba |

## Kolejność montażu

1. Silnik do ściany bazy: 2 × M3 × 8 przez uszy i owale, nakrętki po stronie sprzęgła. Wstępnie dokręcić w środku owali.
2. ULN2003 na słupki pod płytą: 4 × M3 × 16 stożkowe od góry płyty, nakrętki od strony elementów. Wpiąć wtyk silnika.
3. Sprzęgło na wałek silnika.
4. Zdjąć przednią korbkę. Wsunąć bazę na jaskółkę od przodu prowadnicy, nasuwając sprzęgło na czop, aż palce oprą się o czoło prowadnicy. Ustawić silnik współosiowo w owalach, dokręcić uszy i śruby sprzęgła. Zablokować bazę śrubą M4.
5. W obudowie: Arduino nałożyć otworem przy D8–D13 na kołek i przykręcić 3 × M3 × 12 od spodu.
6. Gniazdo DC wkręcić w lewą ścianę (kołnierz na zewnątrz, nakrętka w środku) i przylutować przewody.
7. Przewody wkręcić w zacisk SBC-Buck02 (IN+, GND, OUT), potem przyłożyć moduł do słupków przedniej ściany i wkręcić 3 × M3 × 12 od zewnątrz, nakrętki od strony elementów.
8. Płytkę IR przyłożyć do tulei na prawej ścianie: 2 × M2,5 × 12 od środka obudowy, nakrętki nylonowe na płytce. Kabel JST przełożyć przez przepust Ø7.
9. Podłączyć przewody Dupont do Arduino i do ULN2003 (IN1–IN4, zasilanie).
10. Obudowę dosunąć od dołu (sprzęgło przechodzi przez wycięcie U) i przykręcić 4 wkrętami M3 do PLA od góry płyty przez ucha.

Obudowę można zdjąć bez zdejmowania bazy z prowadnicy i bez zdejmowania zestawu ze statywu.

## Druk

Bez podpór, warstwa w stronę dokładności: v7 drukowana dyszą 1,0 mm wchodziła na jaskółkę tylko na ok. 1 cm, dlatego v8 ma luz 0,5 i płytszą wargę. Szczęki najlepiej drukować dyszą 0,4–0,6; po wydruku sprawdzić pasowanie i w razie potrzeby zmienić `arca_fit`.

- **Baza** — górą płyty na stole (obrót 180° wokół Y w `baza_napedu.py`). Szczęki, palce, ściana silnika, wzmocnienia i słupki ULN rosną do góry. Skos wargi to 45°, a pod wargą rowek się rozszerza, więc nie ma nawisów. Pogłębienia ULN są przy stole. Kieszeń nakrętki M4 jest otwarta od góry. Krótkie mostki: owale w ścianie silnika (Ø10 i Ø3,4), otwór M4 w szczęce.
- **Obudowa** — dnem na stole. Ucha, słupki przetwornicy, tuleje i podpórki IR mają skos 45° od spodu (łza ostrzem w dół). Pogłębienia w dnie i przedniej ścianie zwężają się pod 45°. Krótkie mostki: otwory USB-C i DC Arduino (≤ 13 mm), gniazdo DC Ø11, przepust IR Ø7, otwory M2,5 i M3, wycięcie U ma okrągłe dno.

Sprawdzone: każda część to jedna poprawna bryła, złożenie bez kolizji z atrapami.

</details>

## Przymiarka wydruku v8 (2026-12-03)

- **Mocowanie Arca pasuje idealnie** (`baza_napedu_20261202_220745.stl`). Parametry szczęk, blokady M4 i palców oporowych są wzorcem do przenoszenia — zestawienie w `PLAN_SLIDERA.md` („Sprawdzone mocowanie Arca”). Nie zmieniać ich w kolejnych wersjach.
- **Współosiowość** wałka silnika i śruby prowadnicy — bardzo dobra.
- **Sprzęgło 25 mm:** 4-milimetrowa ściana skraca wałek silnika. W sprzęgle (Y 2,5…27,5) jest ok. **5,5 mm** wałka (koniec w Y 22) i ok. 9,5 mm czopu śruby. Powinno wystarczyć — do sprawdzenia po montażu sprzęgła. Jeśli za mało: pogłębienie Ø21 × 2 w ścianie od strony sprzęgła (+2 mm) i kontrola, gdzie wypada śruba sprzęgła względem spłaszczenia wałka.
- **ULN2003** jest tuż przy silniku (`uln_motor_gap` 2) i trudno go przykręcić. W następnej wersji min. 10 mm dostępu na narzędzie.
- **SBC-Buck02:** zacisk śrubowy jest od strony podwójnych otworów, a przed nim zostaje tylko `buck_clear` 1,5 mm. Na przykręcane przewody (często wiązka kilku) potrzeba **20–25 mm** wolnego miejsca.
- Spód aparatu jest **23 mm** nad górą jaskółki (zmierzone; `camera_clamp_height` 24 → 23).
- Obudowa wysunięta 110 mm przed prowadnicę przeszkadza, bo obiektyw patrzy w jej stronę — stąd [wariant 3](szkice/wariant3.png) (po obejrzeniu: nieporęczny) i [wariant 4 „L”](szkice/wariant4.png).

## ZMIERZ — przed drukiem docelowym

- [x] Profil jaskółki: pionowy pas, skos i jego głębokość → `rail_land_height`, `rail_bevel`, `lip_cover`; pasowanie → `arca_fit` (wydruk v8 pasuje, 2026-12-03).
- [x] Sprzęgło: Ø18,5 × 24,5; czoło silnika ↔ czoło prowadnicy przy wałkach do oporu 26 mm → `coupler_diameter`, `coupler_length`, `coupler_play` (2026-12-04).
- [ ] Sprzęgło na wydruku: luz osiowy 0,5 + 0,5 mm (`coupler_play`, przyjęto 1 mm łącznie); położenie śrub sprzęgła względem spłaszczenia wałka.
- [ ] Grubość uszu silnika → `motor_ear_thickness` (przyjęto 1,0); nakrętki M3 przy uskokach → `nut_flats`, `nut_stop_clear`.
- [x] Spód aparatu nad jaskółką: 23 mm → `camera_clamp_height`.
- [ ] Obiektywy: wysokość osi nad jaskółką i średnice (szkice wariantów 3 i 4 zakładają oś ok. Z +56, Ø62 i Ø79).
- [ ] Oś śruby w X i Z (łożysko Ø9) → `screw_axis_x`, `screw_axis_z`.
- [ ] Czop po zdjęciu korbki: długość i średnica → `screw_stub`, `screw_diameter`, otwory sprzęgła.
- [ ] Czoło prowadnicy: co wystaje (zaślepka, łożysko) w strefie palców oporowych (\|X\| 11,5…22, Z 0…−10).
- [ ] Płytka statywowa: przód w skrajnym przednim położeniu → `tripod_front_y`; zacisk głowicy: wysunięcie przed płytkę i odległość góry pod prowadnicą → `tripod_clamp_overhang`, `tripod_clamp_drop`. **Luz pod sprzęgłem to tylko 0,75 mm (v8: 0,5).**
- [ ] Czujniki pilota a6000 i a7 II (X, Y, Z przy założonym aparacie) → `camera_sensors`.
- [ ] ULN2003: wymiary płytki, otwory i wysokość elementów z wtykami → `uln_length`, `uln_width`, `uln_hole_inset`, `uln_parts` (wyznacza głębokość obudowy).
- [ ] SBC-Buck02: otwory (ze zdjęcia, ±0,3), wysokość elementów → `buck_holes`, `buck_parts`.
- [ ] UNO R4 WiFi: położenie USB-C i gniazda DC → `usb_c_center_y`, `jack_center_y`.
- [ ] Wtyki Dupont na listwach Arduino z zagięciem → `dupont_top`, `dupont_bend`.
- [ ] Gniazdo DC panelowe: gwint, nakrętka, długość za ścianą → `dc_panel_hole`, `dc_panel_nut`, `dc_panel_depth`.
- [ ] Wtyk JST płytki IR z zagięciem kabla → `plug_reach`; łeb M2,5 → `ir_screw_head_*`.
- [ ] Płytka IR: wysokość najwyższych elementów i położenie odbiornika → `ir_parts_height`, `receiver_xy` (ściana tunelu i okienko).

## Otwarte kwestie

- **Przymiarka wydruku v9:** czy pokrywa zamyka się bez dociskania prostych wtyków oraz czy przy skrajnym przesuwie zostaje luz przy głowicy. Przyjęto wymiary wtyków ze szkicu, nie z pomiaru.
- **Źródło zasilania w terenie.** Akumulator 12 V albo powerbank USB-C PD z kablem-wyzwalaczem 12 V (5,5/2,1).
- Krańcówki: jeszcze bez miejsca.
- Jeśli zacisk głowicy okaże się wyższy, sprzęgło trzeba będzie skrócić albo przesunąć zakres ruchu (`tripod_front_y`).

## Historia zmian

- 2026-12-05 v9 — wzmocnione połączenie tunelu IR z korpusem: ciągły klin 6 × 6 mm od spodu dna, przy prawej ścianie. Wysokość styku 8,4 zamiast 2,4 mm; wnętrze tunelu, przewód, płytka, śruby i gabaryty bez zmian. Druk tylną ścianą na stole bez dodatkowych podpór. Nowy STL tylko korpusu: `obudowa_elektroniki_v9_20261205_223113.stl`; baza i pokrywa pozostają poprzednie.
- 2026-12-05 v9 — osłona IR zastąpiona boczną obudową (tunelem) na całej długości korpusu, bez skosów 45°: ściana zewnętrzna X 46,6…54,1 z okienkiem Ø6→10 nad odbiornikiem i dwoma otworami Ø6 na wkrętak (górny otwarty do płyty), dno Z −40, dach z płyty bazy (od Y 27 spód Z 1, wycięcie nad wiązką D5, tył otwarty). Płytka i celowanie bez zmian. M2,5 × 12 wkręcane z zewnątrz, nakrętki w gniazdach w korpusie. Prawe łączniki bazy zastąpione 2 × M3 × 10 przez ścianę tunelu (nakrętki wsuwane od środka tunelu). Tuleje płytki okrągłe (bez łzy po druku dnem). Szerokość 98 mm. Złożenie, nasuwanie i dojście narzędzi bez kolizji, nowe STL bazy i korpusu.
- 2026-12-05 v9 — osłona IR wzmocniona: żebro na korpusie z trójkątną podporą od spodu, na bazie klin w narożniku (ściana – daszek – górna krawędź płytki) i pionowy pasek 8 × 2 przed środkiem płytki z okienkiem Ø5 na odbiornik. Pasek opiera się o czoło żebra (cofnięte pod nim do X 46,2, luz 0,4), więc korpus dalej nasuwa się od dołu. Lico osłony w X 48,6 (płytka z elementami 7,2 mm wg Mousera; atrapa z odbiornikiem). Druk bez podpór, złożenie i próba nasuwania bez kolizji, nowe STL bazy i korpusu.
- 2026-12-05 v9 — niepełna osłona płytki IR przed uderzeniem: daszek na płycie bazy (poszerzenie do X 47,5 od Y 27, spód Z 1) i żebro 2 mm na korpusie pod dolną krawędzią płytki (od JST za przepustem, od D5 ścięte 45° — druk bez podpór). Lico płytki, D5 i kabel JST otwarte; wiązka D5 wolna do 76°. Złożenie bez kolizji, nowe STL bazy i korpusu, podgląd `szkice/widok_oslony_ir_v9.png`.
- 2026-12-05 v9 — korpus drukowany na płasko (tylną ścianą na stole). Dwa prawe łączniki bazy (przy IR, Y 41 i 51,1) połączone w jeden blok: szczelina 1,1 mm nad przednim łącznikiem wymagałaby podpory, która się tam nie mieści. Złączane są łączniki na tej samej osi X ze szczeliną < `pad_merge_gap` (5 mm). Otwory i kieszenie nakrętek bez zmian, złożenie bez kolizji, nowy STL korpusu.
- 2026-12-05 v9 — wszędzie nylonowe śruby krzyżowe z łbem soczewkowym (DIN 7985 / ISO 7045): pogłębienia stożkowe usunięte, w płycie bazy wybrania Ø6,6 × 2,7 na łby. Wkręty do PLA zastąpione nakrętkami M3 w kieszeniach łączników korpusu (baza: wsuwane od środka w X, pokrywa: w Z); prawy przedni łącznik bazy przeniesiony do Y 41, za łby śrub IR; łączniki pokrywy węższe (przy przetwornicy). Blokada Arca M5 × 20 zamiast M4 (otwór 5,5, kieszeń 8,3 × 4,5); v8 zachowuje M4. Złożenie bez kolizji (z atrapami łbów i nakrętek), nowe STL, podgląd `szkice/widok_sruby_v9.png`.
- 2026-12-04 v9 — silnik wpuszczony w ścianę: korpus przechodzi przez wycięcie U otwarte w dół, uszy przykręcone od strony sprzęgła (M3 × 8, łby przy sprzęgle), nakrętki za ścianą blokowane uskokami. Płaszczyzna uszu w Y 27 (tuleja 1,5 + sprzęgło 24,5 + luz 1), wałek silnika w sprzęgle 8 mm (było 5,5), cały odcinek ponad tuleją. Sprzęgło zmierzone Ø18,5 × 24,5. Uskok obudowy przesunięty do Y 23,6 (1 mm do czoła silnika). Złożenie bez kolizji, nowe STL trzech części, podgląd `szkice/widok_silnika_v9.png`.
- 2026-12-03 v9 — wdrożony wariant 4b. Wspólna geometria mocowania Arca i silnika z v8. Trzy szczelne STL; złożenie bez kolizji z modelowanymi prostymi wtykami, strefą przewodów przetwornicy i łbami śrub IR. Do przymiarki fizycznej.
- 2026-11-29 — pierwsza wersja zespołu: baza Arca + ściana silnika, obudowa elektroniki, uchwyt IR. Złożenie bez kolizji (kontrola przecięć brył z atrapami).
- 2026-11-29 v2 — elektronika na śrubach M3 z łbem stożkowym od spodu (pogłębienia 90°, przeloty Ø3,4) i kołek ustalający przy D8–D13. Płytka IR obrócona: na aparat świeci dioda boczna D5 (wcześniej przód płytki z D4 i odbiornikiem). Kabel w krytym kanale pod uchwytem. Złożenie bez kolizji, STL szczelne.
- 2026-11-29 v3 — `ir_beam_elevation` 55° → 30° (wiązka bliżej prowadnicy), nowy parametr `ir_wedge_front_margin` = 1. Uchwyt niższy (22 mm). Przepust kabla i otwory uchwytu w bazie przesunięte do Y ≈ 21. Złożenie bez kolizji.
- 2026-11-29 v4 — ucho bazy i stopka uchwytu IR wydłużone do przodu obok ściany silnika (do Y 40,3); klin przesunięty do przodu z zapasem wokół tulei. Płytka IR na 2 × M2,5 od tyłu klina, gniazda łbów prostopadłe do osi śruby (wcześniej otwory pilotowe wychodziły skośnie przez tył klina). Tylna śruba M3 uchwytu przeniesiona między gniazda. Złożenie bez kolizji, STL szczelne.
- 2026-11-29 v5 — zasilanie: przetwornica Joy-IT SBC-Buck02 na nowej wyjmowanej płytce (`plytka_przetwornicy.py`), w poprzek nad Arduino, elementami w dół. Płytka leży na półkach z ogranicznikami, dociska ją baza. Obudowa głębsza (wnętrze 35 → 58,5) i szersza o 2 × 4 mm (korytarze na przewody); baza też szersza, blokada Arca M4 × 16–20. Otwór Ø11 na gniazdo DC w lewej ścianie zamiast Ø6 w przedniej. Uchwyt IR bez zmian. Złożenie bez kolizji (także atrapy przetwornicy, gniazda DC i strefy wtyków Dupont), STL szczelne.
- 2026-11-29 v6 — przetwornica przeniesiona z płytki w poprzek nad Arduino na wsuwane sanki pionowo przy lewej ścianie, za Arduino; zacisk u góry, dostępny po zdjęciu bazy. Półki i ograniczniki zastąpione prowadnicami (warga z tylnej ściany + kątownik), ULN2003 przesunięty do prawej ściany. Wymiary obudowy i bazy bez zmian; baza i uchwyt IR bez zmian. Złożenie bez kolizji, STL szczelne.
- 2026-11-29 v7 — sanki i prowadnice usunięte. SBC-Buck02 jest przykręcony wprost do lewej ściany, obrócony o 90°: długim bokiem wzdłuż Y, od tylnej ściany nad tylny koniec Arduino (nad wolną listwę A0–A5). Zacisk i dwa otwory są z przodu, przewody idą do przodu. Słupki na ścianie mają skos 45°, śruby M3 × 12 stożkowe wkręca się od zewnątrz, nakrętki są od strony elementów. ULN2003 odsunięty od prawej ściany (słupki już się z nią nie zrastają). Wymiary obudowy, baza i uchwyt IR bez zmian. Złożenie bez kolizji, STL szczelny.
- 2026-12-02 v8 — przebudowa po zakupie prowadnicy: jaskółka Arca jest u góry, a pod prowadnicą przykręcona płytka statywowa, więc obudowa pod płytą wchodziłaby w kadr. Układ fizyczny (Z = 0 na górze jaskółki). Płyta-pokrywa leży na jaskółce, szczęki obejmują ją od dołu (luz 0,5, płytsza warga, palce oporowe o czoło prowadnicy). Oś silnika obniżona do osi śruby (Z −9, łożysko 0,5 mm nad spodem profilu). Obudowa wisi przed czołem prowadnicy (wysięg 110 mm), sprzęgło odkryte, wycięcie U w tylnej ścianie. ULN2003 pod pokrywą, przetwornica na przedniej ścianie, gniazdo DC w lewej. Uchwyt IR usunięty: płytka IR na zewnątrz prawej ściany (grip a6000 i a7 II), 27°, odchyłka 5–6° dla obu aparatów. IR M2,5 × 12 (nakrętka nylonowa). Złożenie bez kolizji, obie części to jedna poprawna bryła.
- 2026-12-03 — przymiarka wydruku v8: mocowanie Arca pasuje idealnie (parametry oznaczone w `naped_model.py` jako sprawdzone), współosiowość silnika bardzo dobra. Uwagi: mało wałka w sprzęgle (ok. 5,5 mm), ULN2003 bez dostępu przy silniku, za mało miejsca przed zaciskiem przetwornicy. `camera_clamp_height` 24 → 23 (pomiar). Szkic wariantu 3 „siodło” (`szkice/wariant3.png`) — po obejrzeniu odrzucony jako nieporęczny. Szkic wariantu 4 „L” (`szkice/wariant4.png`, elektronika pionowo pod silnikiem) — wymagał wtyków 90°, które odpadają (gotowe przewody z prostymi wtykami). Szkic wariantu 4b (`szkice/wariant4b.png`): obudowa +8 mm w lewo, płytki przesunięte, proste wtyki — wybrany do modelowania CAD. Moduł Arca pozostaje bez zmian; przed finalizacją modelu sprawdzić wymiary wtyków i ULN. Bez nowych STL.
