# Napęd przedni — baza Arca + silnik + elektronika + IR w jednym zespole

## Cel

Jeden zamknięty zespół na przednim końcu prowadnicy W-200, od strony obiektywu. Zespół zawiera:

- wsuwane mocowanie Arca,
- silnik połączony sprzęgłem z wałem prowadnicy (korbkę zdejmujemy),
- Arduino UNO R4 WiFi, ULN2003 i przetwornicę 5 V w obudowie pod spodem,
- nadajnik IR z boku, na niskiej wysokości.

Wszystko jest w jednym miejscu, więc nie ma długich przewodów sygnałowych wrażliwych w terenie. Przewody biegną wewnątrz konstrukcji. Ponad prowadnicę wystaje tylko ściana silnika, a IR stoi obok prowadnicy, więc żaden element nie wchodzi w kadr.

Wymiary są domyślne i niezweryfikowane. Skorygujemy je po pomiarach i próbnych wydrukach (lista **ZMIERZ** niżej).

## Układ współrzędnych (wspólny dla wszystkich części)

- **Y** — oś prowadnicy. Y = 0 to czoło prowadnicy, z którego wychodzi śruba. Prowadnica biegnie w −Y. Obiektyw patrzy w +Y, ponad napędem.
- **X+** — prawo patrząc zza aparatu, czyli strona gripu a6000.
- **Z = 0** — spód prowadnicy, czyli powierzchnia, którą obejmuje rowek Arca.

## Części

| Skrypt | STL | Opis | Orientacja druku |
|---|---|---|---|
| `baza_napedu.py` | `baza_napedu_*.stl` | płyta 5 mm z rowkiem Arca, progiem, ścianą silnika, 4 uchami do obudowy i prawym uchem pod IR | płytą na stole, rowek do góry |
| `obudowa_elektroniki.py` | `obudowa_elektroniki_*.stl` | korytko na Arduino i ULN2003, ze słupkami przetwornicy na lewej ścianie i otworem na gniazdo DC; pokrywą jest spód bazy | dnem na stole |
| `uchwyt_ir_przedni.py` | `uchwyt_ir_przedni_*.stl` | klin pod płytkę IR na uchu bazy, z krytym kanałem kabla od spodu | stopką na stole |
| `zlozenie_podglad.py` | — | podgląd całości z atrapami, kontrola kolizji i celowania IR | — |
| `naped_model.py` | — | **wszystkie parametry** i funkcje budujące (nie eksportuje) | — |

Parametry zmieniaj tylko w `naped_model.py`. Skrypty części importują go i przeładowują (`importlib.reload`), więc w CQ-Editorze zmiana jest widoczna po ponownym uruchomieniu skryptu części.

```sh
cd modele_konstrukcyjne
PY=../../../cadquery_models/.venv/bin/python
$PY naped_przedni/baza_napedu.py
$PY naped_przedni/obudowa_elektroniki.py
$PY naped_przedni/uchwyt_ir_przedni.py
$PY naped_przedni/zlozenie_podglad.py    # kolizje + kąty IR, bez STL
```

## Rozmieszczenie

```
przód (+Y) ◄──────── schemat z boku, nie w skali ────────► tył (−Y)

 silnik  │ściana│ sprzęgło, obok IR (X+) │próg│ prowadnica z wózkiem
 Y 32…51 │28…32 │         3…28           │0…3 │ 0 … −200
 ────────┴──────┴────────────────────────┴────┴═ rowek Arca Y 0…−60,5
 ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ baza 5 mm = pokrywa obudowy ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
 │ gniazdo DC (X−)     przewody ◄ zacisk│ SBC-Buck02 wysoko na lewej │
 │ wtyki VIN/GND, D3, D8–D11   ◄───────│ ścianie, Y −11…−57, Z −9…−40│
 │                    (A0–A5 bez wtyków pod modułem)                │
 │ USB-C, DC │ Arduino R4 (Y 50…−18)  │ ULN2003 nisko, za Arduino   │
 └──────────────────── obudowa, Z −5…−65,9 ─────────────────────────┘

widok z góry, tył obudowy (Y −11…−58):
 X− ściana │ słupki │ PCB │ elementy ► │ 2,8 mm │ ULN2003 (niżej) │ 3 mm │ ściana X+
```

| Element | Położenie (domyślne) |
|---|---|
| Rowek Arca | Y −60,5…0, szerokość 38,4 (38 + `arca_fit`), szczęki do Z 5,4 |
| Próg dla czoła prowadnicy | Y 0…3, wys. 6 (pod sprzęgłem) |
| Wnęka sprzęgła | Y 3…28 (`coupler_space` = 28) |
| Ściana silnika | Y 28…32, X ±25, góra Z 29; żebra po stronie silnika |
| Silnik 28BYJ-48 | na przedniej stronie ściany, korpus **w dół**, przez okno w płycie |
| Obudowa | X ±33,9, Y −60,5…55,5, Z −5…−65,9 (wnętrze 62,9 × 58,5) |
| Arduino | wzdłuż Y, krawędź USB-C/DC z przodu (Y 50,1), na 4 słupkach 5 mm (3 śruby + kołek); po bokach korytarze 4 mm na przewody |
| ULN2003 | za Arduino: X −7,5…27,5, Y −23,5…−56, na 4 słupkach (4 śruby); słupki 3 mm od prawej ściany |
| Strefa wtyków Dupont | do Z −30,4 (wtyk 22,5 + zagięcie 4 nad PCB): cała listwa cyfrowa (X+) i listwa zasilania (X−, Y 3,4…23,7); A0–A5 bez wtyków |
| SBC-Buck02 | na 3 słupkach 3,5 mm na lewej ścianie, elementami w +X: PCB od X −28, elementy do X −10,4; Y −57,1…−11,1 (nad Arduino od Y −18,5); Z −40…−9; zacisk z przodu |
| Gniazdo DC (panelowe) | lewa ściana (X−), Y 30, Z −15, otwór Ø11 |
| Uchwyt IR | na bazie i prawym uchu, X 17…49,8, Y 3,5…27,5; obok ściany silnika (X ≥ 27) do Y 40,3; wys. 23, płytka Z ≈ 10…24,5, D5 w X 38,9, Y 10,5, Z 24,3 |

**Silnik korpusem w dół.** Wałek 28BYJ-48 jest przesunięty o 8 mm od osi korpusu. Gdy korpus jest pod osią śruby, silnik nie wystaje ponad ścianę, a puszka z przewodem wchodzi przez okno w płycie prosto do obudowy. Ustawienie odwrotne daje `motor_body_down = False`.

**Elektronika w korytku zamiast na dystansach pod bazą.** Obudowa przykręcana od spodu bazy (4 × M3 przez ucha) daje zamkniętą całość i drukuje się bez podpór. Arduino i ULN leżą obok siebie, co daje niższą całość niż ULN pod Arduino. Obudowę można zdjąć bez zdejmowania bazy z prowadnicy.

**Śruby elektroniki od spodu, z łbem wpuszczonym.** Słupki Ø7 mają przelot Ø3,4. Od spodu dna jest pogłębienie stożkowe 90° Ø6,6 (+0,3 mm cylindrycznie), pod śrubę M3 z łbem stożkowym (DIN 965 / ISO 10642). Nakrętka idzie na płytkę od góry. Łby nie wystają poza dno. Pogłębienie zwęża się ku górze pod 45°, więc drukuje się bez podpór. Stos: dno 2,4 + słupek 5 + PCB 1,6 + nakrętka 2,4 = 11,4 mm, więc wystarczy M3 × 12. Otwór Arduino przy złączu D8–D13 (15,24; 50,80) ma zamiast śruby kołek ustalający Ø2,8 × 2,5 (`arduino_peg_hole`), bo obok złącza nie mieści się nakrętka. Po zmianie na `None` będzie tam czwarta śruba.

**Przetwornica wysoko na lewej ścianie, nad tylnym końcem Arduino.** Silnik i IR (impulsy ok. 0,4 A) zasila Joy-IT SBC-Buck02 (9–35 V → 5 V, 5 A, 46 × 31 × 19 mm, 3 otwory Ø3,2). Moduł jest przykręcony wprost do lewej ściany, długim bokiem wzdłuż Y: od tylnej ściany (1 mm, `buck_rear_gap`) do Y −11, czyli ok. 7 mm nad tylny koniec Arduino. Elementy patrzą do wnętrza (+X).

- Krawędź z zaciskiem i dwoma otworami jest z przodu. Przewody wychodzą z zacisku do przodu nad listwą A0–A5, a dalej górą: do gniazda DC wzdłuż lewej ściany, do ULN i IR. Przewody wkręca się w zacisk przed przykręceniem modułu.
- Pod modułem jest listwa A0–A5 (do Z −48,4), a moduł kończy się 8,4 mm wyżej (Z −40). Na A0–A5 nie może być wtyków Dupont. Przed zaciskiem zostaje 11 mm (`buck_wire_gap`) na przewody, zanim zaczną się wtyki VIN/GND. Używane piny (D3, D8–D11, VIN, GND) są poza tym obszarem. I²C jest dostępne na złączu Qwiic.
- Górna krawędź modułu jest 4 mm pod bazą (`buck_top_gap`). Łeb tylnej śruby musi minąć ucho obudowy na zewnątrz ściany, żeby było miejsce na wkrętak (assert).
- Słupki mają Ø5,5 × 3,5 mm (luty THT ≤ 2 mm). Od spodu mają skos 45° (przekrój łzy ostrzem w dół), więc drukują się na pionowej ścianie bez podpór. Skos kończy się 1 mm przed płytką, żeby nie dotykał lutów.
- Śruby M3 × 12 z łbem stożkowym wkręca się od zewnątrz ściany (pogłębienie 90° jak w dnie), a nakrętki są od strony elementów. Stos: ściana 2,4 + słupek 3,5 + PCB 1,6 + nakrętka 2,4 = 9,9 mm. Wkrętak pracuje z zewnątrz. Nakrętki trzyma się od góry, po zdjęciu bazy, palcem, pęsetą albo kluczem 5,5.
- ULN2003 jest odsunięty od prawej ściany (`uln_side_gap` 4). Jego słupki są 3 mm od ściany, a w rzucie z góry lewa krawędź płytki jest 2,8 mm od elementów przetwornicy. Dzięki temu wtyki na ULN nie trafiają w moduł.
- Moduł nie wyznacza już głębokości obudowy (wnętrze 58,5 mm). Minimum to ok. 52 mm i wynika z nakrętki gniazda DC nad wtykami Dupont.

Wcześniejsze warianty:

- v5: moduł był elementami w dół na płytce w poprzek nad Arduino, a zacisk był skierowany na ścianę;
- v6: moduł stał pionowo na wsuwanych sankach. Zacisk był pod bazą, więc przewody znów szły w ścianę, a słupki ULN zrastały się z prawą ścianą.

**Gniazdo DC w lewej ścianie (X−), wysoko.** Okrągły otwór Ø11 (`dc_panel_hole`, typowo DC-022B 5,5/2,1 z gwintem ~M11 — ZMIERZ) jest w Y 30 i 10 mm pod górą obudowy. Ta strona jest z dala od IR (X+) i od obiektu przed slajderem. Przewody do zacisku przetwornicy (z przodu modułu, Y −11) biegną górą wzdłuż lewej ściany, nad wtykami Dupont; przewód do pinu VIN Arduino jest krótki. Nakrętka (Ø16 po przekątnej) mieści się pod bazą, a korpus z lutówkami (20 mm) kończy się przed przewodem silnika. Otwór Ø6 na przewód 5 V w przedniej ścianie usunięty.

**IR z boku, dioda boczna D5 na aparat.** Płytka 5990 ma dwie diody nadawcze, sterowane równolegle. D4 świeci prostopadle do przodu płytki. D5 (`LED_1206_SIDE`, wycięcie w krawędzi naprzeciw JST, x = 24,9 mm) świeci w płaszczyźnie płytki, wzdłuż jej długiego boku. Odbiornik jest pośrodku i patrzy prostopadle. Do wyzwalania używamy D5. Dlatego długi bok płytki leży w płaszczyźnie pionowej wzdłuż Y:

- koniec z D5 jest u góry i z tyłu (od strony aparatu), a koniec z JST nisko z przodu;
- oś D5 jest nachylona do płaszczyzny prowadnicy o `ir_beam_elevation` = 30° i patrzy w −Y, nisko wzdłuż prowadnicy;
- przód płytki (D4 i odbiornik) patrzy w górę i do przodu, i nie jest używany;
- `ir_yaw` (+ obraca wiązkę w stronę +X) pozwala skorygować kierunek w poziomie.

Przy 30° płytka zajmuje w osi Y ok. 22 mm. Ucho bazy i stopka uchwytu przy ścianie silnika kończą się na Y 27,5. Obok ściany (X ≥ `ir_tab_ext_x0` = 27, bez wpływu na silnik i żebra) sięgają do przodu, do Y 40,3 (`ir_tab_front`). Klin jest przesunięty do przodu tak, żeby:

- zostało ok. 4 mm zapasu za krawędzią z D5 (`ir_wedge_rear_margin` ≥ 3) i 2 mm przed JST (`ir_wedge_front_margin`); tuleje leżą w całości na klinie;
- za gniazdami łbów śrub płytki zostało `ir_seat_wall` = 2 mm materiału.

**Śruby płytki IR od tyłu klina.** Dwie śruby M2,5 × 10 (DIN 912 Ø4,5 lub ISO 7380 Ø4,7) idą od tyłu przez klin, tuleję i płytkę. Nakrętka jest na przodzie płytki. Gniazdo łba Ø5,2 ma płaskie dno prostopadłe do osi śruby, 2,8 mm pod powierzchnią klina (`ir_seat_z`). Kanał gniazda wychodzi skośnie (30° od pionu) w tylnej ścianie klina, na wysokości Z ≈ 8–14; tędy wchodzi śruba i śrubokręt. Pole R7 jest 2,85 mm od otworu, a narożnik nakrętki sięga 2,9 mm. Dlatego nakrętka powinna być nylonowa albo obrócona płaskim bokiem do R7, bo otwór jest metalizowany. Tylna śruba M3 uchwytu (X 38,9) stoi między kanałami gniazd.

Wtyk JST wychodzi z przodu klina w dół, nad przedłużoną stopką (koniec wtyku Y ≈ 37,3, stopka do 40,3). Krótki odcinek kabla między wtykiem a kanałem jest odkryty od góry. Kabel wchodzi w kryty kanał 7 × 4,5 mm w spodzie uchwytu (`ir_groove_*`) i biegnie w stronę prowadnicy do przepustu Ø7 w bazie (X 23). Stamtąd schodzi do obudowy nad złącza cyfrowe Arduino. Dach kanału tworzy uchwyt, a dno górna powierzchnia bazy.

## Kontrola celowania IR (wynik `zlozenie_podglad.py`)

Czujnik pilota a6000 szacuję na przodzie gripu, ok. X 45 i Z 100. Dioda D5 jest w X 38,9, Y 10,5, Z 24,3, a jej oś to (0; −0,87; 0,50). Wiązka Ø4 sprawdzona na 250 mm: nie zahacza o prowadnicę (X ±19, do Z 38), bazę ani uchwyt.

| Przód aparatu w Y | Elewacja kierunku na czujnik | Odchyłka od osi D5 |
|---:|---:|---:|
| 0 | 81° | 52° |
| −40 | 56° | 27° |
| −80 | 40° | 10° |
| −120 | 30° | 2° |
| −155 | 25° | 6° |

Kąt 30° najlepiej celuje przy aparacie dalej od napędu (Y −80…−155, odchyłka ≤ 10°). Przy aparacie tuż przy napędzie odchyłka rośnie do 52°; tego skraju nie planujemy używać. Jeśli test 1 z `PLAN_SLIDERA.md` wypadnie tam słabo, zwiększ `ir_beam_elevation` (55° dawało 4–32° w całym zakresie) albo zmień `ir_yaw`. Nie wiadomo jeszcze, czy wózek nie zasłoni wiązki (ZMIERZ: szerokość wózka).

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

[Lista śrub, wkrętów i nakrętek na jeden kompletny napęd v7](SRUBY.md). Pozostały osprzęt:

| Ilość | Element | Gdzie |
|---:|---|---|
| 1 | przetwornica Joy-IT SBC-Buck02 | zasilanie 5 V silnika i IR |
| 1 | gniazdo DC 5,5/2,1 panelowe, przykręcane (np. DC-022B, otwór Ø11) | lewa ściana obudowy |
| 1 | dioda Schottky 1N5822 (opcjonalnie), złączka WAGO 221 | ochrona polaryzacji, wspólna masa |
| 1 | sprzęgło 5 mm → średnica czopu śruby, Ø ≤ 19, dł. ≤ 25 | silnik ↔ śruba |

## Kolejność montażu

1. Silnik do ściany: wstępnie dokręcić w środku owalnych otworów.
2. Sprzęgło na wałek silnika.
3. Zdjąć korbkę z prowadnicy i wsunąć bazę od tyłu prowadnicy do progu. Sprzęgło nasunąć na czop i ustawić silnik współosiowo w owalnych otworach.
4. Zablokować bazę śrubą M4.
5. Płytkę IR przykręcić do klina: śruby od tyłu przez kanały gniazd, nakrętki na przodzie płytki. Wpiąć kabel JST. Kabel ułożyć w odnodze i kanale pod uchwytem, koniec przełożyć przez przepust Ø7 w bazie. Dopiero wtedy przykręcić uchwyt od spodu 2 × M3.
6. Arduino nałożyć otworem przy D8–D13 na kołek. Arduino i ULN przykręcić śrubami M3 od spodu obudowy, nakrętki od góry. Arduino przykręcić przed przetwornicą, bo nakrętka jego tylnego lewego otworu jest pod modułem. Podłączyć silnik, IR i przewody Dupont (A0–A5 wolne).
7. Gniazdo DC wkręcić w lewą ścianę (kołnierz na zewnątrz, nakrętka w środku) i przylutować przewody.
8. Przy stole: przewody wkręcić w zacisk SBC-Buck02 (IN+, GND, OUT).
9. Moduł przyłożyć do słupków lewej ściany, elementami do wnętrza i zaciskiem do przodu. Wkręcić 3 śruby M3 × 12 od zewnątrz ściany, a nakrętki nakręcić od strony elementów. Przewody do gniazda DC poprowadzić górą wzdłuż lewej ściany, a do ULN i IR w poprzek nad Arduino.
10. Obudowę przykręcić do bazy 4 × M3.

## Druk

Bez podpór. Zwisy powyżej 45° to tylko krótkie mostki:

- poziome otwory w ścianie silnika i szczęce;
- górne krawędzie otworów USB-C i DC (13 mm);
- dna otworów pilotowych;
- dach kanału kabla w uchwycie IR (7 mm);
- dna gniazd łbów M2,5 w uchwycie IR (Ø5,2, pochylone 30° od poziomu);
- górna krawędź otworu gniazda DC (Ø11);
- przeloty M3 (Ø3,4) słupków przetwornicy w lewej ścianie.

Ucha obudowy mają skos 45°, a pogłębienia pod łby, także te poziome w lewej ścianie, zwężają się pod 45°. Słupki przetwornicy na lewej ścianie mają od spodu skos 45°. Sprawdzone: każda część to jedna poprawna bryła, a STL jest szczelny.

## ZMIERZ — przed drugą wersją

- [ ] Profil prowadnicy: szerokość u spodu, wysokość pionowego pasa, skos → `rail_width`, `rail_land_height`, `lip_cover`.
- [ ] Wynik testera Arca → `arca_fit`. Uwaga: kupony drukowały się na stojąco, a rowek bazy leży płasko, więc pasowanie może się różnić.
- [ ] Oś śruby: wysokość nad spodem i przesunięcie w X → `screw_axis_height`, `screw_axis_x`.
- [ ] Czop po zdjęciu korbki: długość i średnica → `screw_stub`, `screw_diameter`, wybór sprzęgła, `coupler_space`.
- [ ] Czy zaślepka czoła prowadnicy przejdzie przez rowek przy wsuwaniu od tyłu.
- [ ] Szerokość wózka i położenie jego pokrętła: czy nie zasłaniają IR w skrajnym przednim położeniu.
- [ ] Gdzie chwyta zacisk statywu: musi być za obudową (Y < −62). Obudowa sięga 66 mm pod spód prowadnicy.
- [ ] UNO R4 WiFi: położenie USB-C i gniazda DC od krawędzi → `usb_c_center_y`, `jack_center_y`.
- [ ] Wtyki Dupont na listwach Arduino: wysokość z zagięciem przewodu → `dupont_top`, `dupont_bend` (muszą zmieścić się pod bazą i pod nakrętką gniazda DC).
- [ ] SBC-Buck02: położenie i średnica otworów (ze zdjęcia, ±0,3), wysokość elementów i lutów → `buck_holes`, `buck_parts`, `buck_leads`; czy nakrętka M3 przy otworach mija zacisk i elementy, a skos słupka luty.
- [ ] Gniazdo DC panelowe: średnica gwintu, nakrętka, długość za ścianą → `dc_panel_hole`, `dc_panel_nut`, `dc_panel_depth`.
- [ ] ULN2003: wymiary płytki i rozstaw otworów → `uln_length`, `uln_width`, `uln_hole_inset`; czy wtyki na ULN mijają przetwornicę.
- [ ] Wtyk JST na płytce IR: długość z zagięciem kabla → `plug_reach`, `ir_groove_*`, `ir_tab_front_extra`.
- [ ] Śruby M2,5: średnica łba i długość → `ir_screw_head_diameter`, `ir_screw_length`; czy nakrętka nie dotyka R7.
- [ ] UNO R4 WiFi: czy nakrętka M3 mieści się przy pozostałych 3 otworach i czy naprawdę nie mieści się przy D8–D13 → `arduino_peg_hole`.
- [ ] a6000: położenie czujnika pilota względem spodu prowadnicy → `cam_sensor_*` w `zlozenie_podglad.py`.

## Otwarte kwestie

- **Źródło zasilania w terenie.** Akumulator 12 V albo powerbank USB-C PD z kablem-wyzwalaczem 12 V (5,5/2,1). Zasilanie jest opisane wyżej.
- Krańcówki: jeszcze bez miejsca. Na przednią najlepiej nadaje się okolica progu.
- Głębokość obudowy (66 mm pod prowadnicę). Przetwornica już jej nie wyznacza. Wnętrze można spłycić z 58,5 do ok. 52 mm, jeśli zostanie miejsce na przewody.

## Historia zmian

- 2026-11-29 — pierwsza wersja zespołu: baza Arca + ściana silnika, obudowa elektroniki, uchwyt IR. Złożenie bez kolizji (kontrola przecięć brył z atrapami).
- 2026-11-29 v2 — elektronika na śrubach M3 z łbem stożkowym od spodu (pogłębienia 90°, przeloty Ø3,4) i kołek ustalający przy D8–D13. Płytka IR obrócona: na aparat świeci dioda boczna D5 (wcześniej przód płytki z D4 i odbiornikiem). Kabel w krytym kanale pod uchwytem. Złożenie bez kolizji, STL szczelne.
- 2026-11-29 v3 — `ir_beam_elevation` 55° → 30° (wiązka bliżej prowadnicy), nowy parametr `ir_wedge_front_margin` = 1. Uchwyt niższy (22 mm). Przepust kabla i otwory uchwytu w bazie przesunięte do Y ≈ 21. Złożenie bez kolizji.
- 2026-11-29 v4 — ucho bazy i stopka uchwytu IR wydłużone do przodu obok ściany silnika (do Y 40,3); klin przesunięty do przodu z zapasem wokół tulei. Płytka IR na 2 × M2,5 od tyłu klina, gniazda łbów prostopadłe do osi śruby (wcześniej otwory pilotowe wychodziły skośnie przez tył klina). Tylna śruba M3 uchwytu przeniesiona między gniazda. Złożenie bez kolizji, STL szczelne.
- 2026-11-29 v5 — zasilanie: przetwornica Joy-IT SBC-Buck02 na nowej wyjmowanej płytce (`plytka_przetwornicy.py`), w poprzek nad Arduino, elementami w dół. Płytka leży na półkach z ogranicznikami, dociska ją baza. Obudowa głębsza (wnętrze 35 → 58,5) i szersza o 2 × 4 mm (korytarze na przewody); baza też szersza, blokada Arca M4 × 16–20. Otwór Ø11 na gniazdo DC w lewej ścianie zamiast Ø6 w przedniej. Uchwyt IR bez zmian. Złożenie bez kolizji (także atrapy przetwornicy, gniazda DC i strefy wtyków Dupont), STL szczelne.
- 2026-11-29 v6 — przetwornica przeniesiona z płytki w poprzek nad Arduino na wsuwane sanki pionowo przy lewej ścianie, za Arduino; zacisk u góry, dostępny po zdjęciu bazy. Półki i ograniczniki zastąpione prowadnicami (warga z tylnej ściany + kątownik), ULN2003 przesunięty do prawej ściany. Wymiary obudowy i bazy bez zmian; baza i uchwyt IR bez zmian. Złożenie bez kolizji, STL szczelne.
- 2026-11-29 v7 — sanki i prowadnice usunięte. SBC-Buck02 jest przykręcony wprost do lewej ściany, obrócony o 90°: długim bokiem wzdłuż Y, od tylnej ściany nad tylny koniec Arduino (nad wolną listwę A0–A5). Zacisk i dwa otwory są z przodu, przewody idą do przodu. Słupki na ścianie mają skos 45°, śruby M3 × 12 stożkowe wkręca się od zewnątrz, nakrętki są od strony elementów. ULN2003 odsunięty od prawej ściany (słupki już się z nią nie zrastają). Wymiary obudowy, baza i uchwyt IR bez zmian. Złożenie bez kolizji, STL szczelny.
