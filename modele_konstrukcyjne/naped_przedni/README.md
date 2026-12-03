# Napęd przedni v8 — baza Arca + silnik + elektronika + IR w jednym zespole

## Cel

Jeden zamknięty zespół na przednim końcu prowadnicy Koolehaoda W-200, od strony obiektywu:

- płyta-pokrywa wsuwana na jaskółkę Arca (górę prowadnicy), blokowana śrubą M4,
- silnik 28BYJ-48 połączony sprzęgłem 5 × 4 mm z czopem śruby prowadnicy (przednią korbkę zdejmujemy),
- Arduino UNO R4 WiFi, ULN2003 i przetwornica 5 V w obudowie pod płytą, **przed czołem prowadnicy**,
- nadajnik IR (Adafruit 5990) na zewnątrz prawej ściany obudowy, po stronie gripu aparatu.

Ponad płytę (Z = 5) nic nie wystaje, a obudowa wisi pod płytą przed prowadnicą, więc nie wchodzi w kadr. Mocowanie statywowe pod prowadnicą zostaje wolne w całym zakresie przesuwu.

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
| `baza_napedu.py` | `baza_napedu_*.stl` | płyta 5 mm (pokrywa obudowy) ze szczękami Arca, palcami oporowymi, ścianą silnika ze wzmocnieniami i słupkami ULN2003 | górą płyty na stole |
| `obudowa_elektroniki.py` | `obudowa_elektroniki_*.stl` | korytko na Arduino; słupki przetwornicy na przedniej ścianie, gniazdo DC w lewej, tuleje płytki IR na prawej; wycięcie U na sprzęgło w tylnej | dnem na stole |
| `zlozenie_podglad.py` | — | podgląd całości z atrapami, kontrola kolizji i celowania IR | — |
| `naped_model.py` | — | **wszystkie parametry** i funkcje budujące (nie eksportuje) | — |
| `szkice/widoki_v8.py` | `szkice/widoki_v8.png` | przekroje złożenia liczone z modelu | — |

Parametry zmieniaj tylko w `naped_model.py`. Skrypty części importują go i przeładowują (`importlib.reload`), więc w CQ-Editorze zmiana jest widoczna po ponownym uruchomieniu skryptu części. Asserty w `naped_model.py` pilnują luzów między elementami; po zmianie parametru uruchom `zlozenie_podglad.py`.

```sh
cd modele_konstrukcyjne
PY=../../cadquery_models/.venv/bin/python
$PY naped_przedni/baza_napedu.py
$PY naped_przedni/obudowa_elektroniki.py
$PY naped_przedni/zlozenie_podglad.py      # kolizje + kąty IR, bez STL
$PY naped_przedni/szkice/widoki_v8.py      # przekroje → szkice/widoki_v8.png
```

Pliki v7 (z usuniętym uchwytem IR) są w `archiwum_v7/`.

## Rozmieszczenie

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

[Lista śrub, wkrętów i nakrętek na jeden kompletny napęd v8](SRUBY.md). Pozostały osprzęt:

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

## ZMIERZ — przed drukiem docelowym

- [ ] Profil jaskółki: pionowy pas, skos i jego głębokość → `rail_land_height`, `rail_bevel`, `lip_cover`; pasowanie → `arca_fit`.
- [ ] Oś śruby w X i Z (łożysko Ø9) → `screw_axis_x`, `screw_axis_z`.
- [ ] Czop po zdjęciu korbki: długość i średnica → `screw_stub`, `screw_diameter`, otwory sprzęgła.
- [ ] Czoło prowadnicy: co wystaje (zaślepka, łożysko) w strefie palców oporowych (\|X\| 11,5…22, Z 0…−10).
- [ ] Płytka statywowa: przód w skrajnym przednim położeniu → `tripod_front_y`; zacisk głowicy: wysunięcie przed płytkę i odległość góry pod prowadnicą → `tripod_clamp_overhang`, `tripod_clamp_drop`. **Luz pod sprzęgłem to tylko 0,5 mm.**
- [ ] Czujniki pilota a6000 i a7 II (X, Y, Z przy założonym aparacie) → `camera_sensors`.
- [ ] ULN2003: wymiary płytki, otwory i wysokość elementów z wtykami → `uln_length`, `uln_width`, `uln_hole_inset`, `uln_parts` (wyznacza głębokość obudowy).
- [ ] SBC-Buck02: otwory (ze zdjęcia, ±0,3), wysokość elementów → `buck_holes`, `buck_parts`.
- [ ] UNO R4 WiFi: położenie USB-C i gniazda DC → `usb_c_center_y`, `jack_center_y`.
- [ ] Wtyki Dupont na listwach Arduino z zagięciem → `dupont_top`, `dupont_bend`.
- [ ] Gniazdo DC panelowe: gwint, nakrętka, długość za ścianą → `dc_panel_hole`, `dc_panel_nut`, `dc_panel_depth`.
- [ ] Wtyk JST płytki IR z zagięciem kabla → `plug_reach`; łeb M2,5 → `ir_screw_head_*`.

## Otwarte kwestie

- **Źródło zasilania w terenie.** Akumulator 12 V albo powerbank USB-C PD z kablem-wyzwalaczem 12 V (5,5/2,1).
- Krańcówki: jeszcze bez miejsca.
- Jeśli zacisk głowicy okaże się wyższy, sprzęgło trzeba będzie skrócić albo przesunąć zakres ruchu (`tripod_front_y`).

## Historia zmian

- 2026-11-29 — pierwsza wersja zespołu: baza Arca + ściana silnika, obudowa elektroniki, uchwyt IR. Złożenie bez kolizji (kontrola przecięć brył z atrapami).
- 2026-11-29 v2 — elektronika na śrubach M3 z łbem stożkowym od spodu (pogłębienia 90°, przeloty Ø3,4) i kołek ustalający przy D8–D13. Płytka IR obrócona: na aparat świeci dioda boczna D5 (wcześniej przód płytki z D4 i odbiornikiem). Kabel w krytym kanale pod uchwytem. Złożenie bez kolizji, STL szczelne.
- 2026-11-29 v3 — `ir_beam_elevation` 55° → 30° (wiązka bliżej prowadnicy), nowy parametr `ir_wedge_front_margin` = 1. Uchwyt niższy (22 mm). Przepust kabla i otwory uchwytu w bazie przesunięte do Y ≈ 21. Złożenie bez kolizji.
- 2026-11-29 v4 — ucho bazy i stopka uchwytu IR wydłużone do przodu obok ściany silnika (do Y 40,3); klin przesunięty do przodu z zapasem wokół tulei. Płytka IR na 2 × M2,5 od tyłu klina, gniazda łbów prostopadłe do osi śruby (wcześniej otwory pilotowe wychodziły skośnie przez tył klina). Tylna śruba M3 uchwytu przeniesiona między gniazda. Złożenie bez kolizji, STL szczelne.
- 2026-11-29 v5 — zasilanie: przetwornica Joy-IT SBC-Buck02 na nowej wyjmowanej płytce (`plytka_przetwornicy.py`), w poprzek nad Arduino, elementami w dół. Płytka leży na półkach z ogranicznikami, dociska ją baza. Obudowa głębsza (wnętrze 35 → 58,5) i szersza o 2 × 4 mm (korytarze na przewody); baza też szersza, blokada Arca M4 × 16–20. Otwór Ø11 na gniazdo DC w lewej ścianie zamiast Ø6 w przedniej. Uchwyt IR bez zmian. Złożenie bez kolizji (także atrapy przetwornicy, gniazda DC i strefy wtyków Dupont), STL szczelne.
- 2026-11-29 v6 — przetwornica przeniesiona z płytki w poprzek nad Arduino na wsuwane sanki pionowo przy lewej ścianie, za Arduino; zacisk u góry, dostępny po zdjęciu bazy. Półki i ograniczniki zastąpione prowadnicami (warga z tylnej ściany + kątownik), ULN2003 przesunięty do prawej ściany. Wymiary obudowy i bazy bez zmian; baza i uchwyt IR bez zmian. Złożenie bez kolizji, STL szczelne.
- 2026-11-29 v7 — sanki i prowadnice usunięte. SBC-Buck02 jest przykręcony wprost do lewej ściany, obrócony o 90°: długim bokiem wzdłuż Y, od tylnej ściany nad tylny koniec Arduino (nad wolną listwę A0–A5). Zacisk i dwa otwory są z przodu, przewody idą do przodu. Słupki na ścianie mają skos 45°, śruby M3 × 12 stożkowe wkręca się od zewnątrz, nakrętki są od strony elementów. ULN2003 odsunięty od prawej ściany (słupki już się z nią nie zrastają). Wymiary obudowy, baza i uchwyt IR bez zmian. Złożenie bez kolizji, STL szczelny.
- 2026-12-02 v8 — przebudowa po zakupie prowadnicy: jaskółka Arca jest u góry, a pod prowadnicą przykręcona płytka statywowa, więc obudowa pod płytą wchodziłaby w kadr. Układ fizyczny (Z = 0 na górze jaskółki). Płyta-pokrywa leży na jaskółce, szczęki obejmują ją od dołu (luz 0,5, płytsza warga, palce oporowe o czoło prowadnicy). Oś silnika obniżona do osi śruby (Z −9, łożysko 0,5 mm nad spodem profilu). Obudowa wisi przed czołem prowadnicy (wysięg 110 mm), sprzęgło odkryte, wycięcie U w tylnej ścianie. ULN2003 pod pokrywą, przetwornica na przedniej ścianie, gniazdo DC w lewej. Uchwyt IR usunięty: płytka IR na zewnątrz prawej ściany (grip a6000 i a7 II), 27°, odchyłka 5–6° dla obu aparatów. IR M2,5 × 12 (nakrętka nylonowa). Złożenie bez kolizji, obie części to jedna poprawna bryła.
