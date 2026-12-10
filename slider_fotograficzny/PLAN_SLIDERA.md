# Slider makro do Sony a6000 — plan i próby stołowe

Celem jest seria zdjęć z **ręcznie ustawioną, niezmienną ostrością**. Między zdjęciami wózek przesuwa cały aparat wzdłuż osi obiektywu. Arduino odpowiada za pozycje i wyzwolenia; składanie zdjęć w jeden ostry obraz odbywa się później, poza sliderem.

Płytka odniesienia: **Arduino UNO R4 WiFi**. Ma logikę 5 V i może utworzyć własną sieć dla telefonu. Na początek wgrywaj **tylko jeden szkic naraz**. W Arduino IDE wybierz pakiet *Arduino UNO R4 Boards*, płytkę *Arduino UNO R4 WiFi*, właściwy port i monitor portu **115200**. Alternatywa: [polecenia Arduino CLI](KOMENDY.md).

## 1. Ile ramek IR daje jedno zdjęcie?

Szkic: [test_ir_sony.ino](test_ir_sony/test_ir_sony.ino). W menedżerze bibliotek zainstaluj **IRremote 4.4.1** (Armin Joachimsmeyer). Nie potrzebujesz oryginalnego pilota.

| Adafruit 5990 | Połączenie na stanowisku |
|---|---|
| VIN (czerwony) | +5 V stabilizowanego zasilacza modułu |
| GND (czarny) | Minus zasilacza i GND Arduino |
| **IRout (zielony)** | **D3 Arduino** — ten sygnał zapala diody nadawcze |
| IRin (biały) | Nie podłączaj; to sygnał **z odbiornika** |

Nazwy `IRout` i `IRin` w [rozpisce producenta](https://learn.adafruit.com/adafruit-infrared-ir-remote-transceiver/pinouts) oznaczają kierunek **światła**, nie kierunek sygnału na pinie Arduino. **38 kHz dotyczy odbiornika**; nadajnik 940 nm jest sterowany przez Arduino i wysyła Sony SIRC na **40 kHz**. Przy 5 V obie diody razem pobierają impulsowo ok. 400 mA. Na stanowisku zasilaj Arduino przez USB, a moduły z osobnego stabilizowanego 5 V z zapasem prądu (np. 1 A na te testy). Łącz masy, **nie łącz plusa tego zasilacza z pinem 5V Arduino**. Przewody podłączaj przy odłączonym zasilaniu.

1. W a6000 włącz **MENU → Ustawienia → Remote Ctrl → On** ([instrukcja Sony](https://helpguide.sony.net/gbmig/45349331/v1/en/contents/TP0000523251.html)). Ustaw pojedyncze zdjęcie, ręczną ostrość i krótki czas ekspozycji. Na próbę wybierz sam JPEG albo sam RAW, by jeden plik odpowiadał jednemu zdjęciu. Skieruj nadajnik w czujnik z przodu aparatu, np. z 30 cm; osłona obiektywu nie może go zasłaniać.
2. Wyślij w monitorze pojedynczą cyfrę `3`. Oznacza to **jedną próbę**, złożoną z pierwszej ramki i dwóch powtórzeń, nie trzy zdjęcia. Szkic wywołuje `sendSony(0x1E3A, 0x2D, 2, 20)`; [biblioteka](https://github.com/Arduino-IRremote/Arduino-IRremote/blob/v4.4.1/src/ir_Sony.hpp) utrzymuje ok. 45 ms między początkami ramek. Nie wysyła nic po samym włączeniu.
3. Porównaj `1`, `2`, `3` ramki (w razie potrzeby także `4`, `5`). Dla każdego wariantu wykonaj 10 oddzielnych prób z tej samej odległości. Przed każdą poczekaj na gotowość aparatu. Sprawdź każdy przyrost licznika zdjęć: suma 10 może maskować jedno pominięcie i jeden dublet.

| Ramki w próbie | Prób bez zdjęcia | Prób z 1 zdjęciem | Prób z >1 zdjęciem |
|---:|---:|---:|---:|
| 1 | — | — | — |
| 2 | — | — | — |
| 3 | — | — | — |

Wybierz najmniejszą liczbę ramek dającą **dokładnie 1 zdjęcie w każdej z 10 prób** i powtórz serię z docelowego miejsca montażu. Jeżeli nie ma reakcji, sprawdź najpierw diodę `OUT` modułu, przewód D3, ustawienie aparatu i widoczność czujnika. Komunikat w monitorze i błysk `OUT` nie są potwierdzeniem odbioru przez Sony.

## 2. Czy 28BYJ-48 wykonuje pełny obrót?

Szkic: [test_silnika_28byj48.ino](test_silnika_28byj48/test_silnika_28byj48.ino); bez dodatkowych bibliotek. Zacznij z **wolnym wałem**, bez śruby i aparatu.

| ULN2003 | Połączenie |
|---|---|
| IN1, IN2, IN3, IN4 | Odpowiednio D8, D9, D10, D11 Arduino |
| Gniazdo 5-pin | Fabryczna wtyczka silnika **28BYJ-48 w wersji 5 V** |
| `+`, `−` zasilania | Zewnętrzne 5 V i masa; `−` połącz też z GND Arduino |

Nie zasilaj uzwojeń z GPIO ani z USB przez płytkę. Zaznacz pozycję wału wyjściowego kawałkiem taśmy i narysuj kreskę odniesienia na obudowie. Wyślij `+`: po ok. 12 s znacznik powinien wrócić w pobliże kreski. `-` wykonuje analogiczny ruch w przeciwną stronę, `s` przerywa ruch. Na postoju szkic odłącza cewki — **nie utrzymuje obciążenia**.

`HALF_STEPS_PER_TURN = 4096` oznacza **półkroki**, nominalnie na obrót wału **za przekładnią**. Rzeczywiste przełożenie zależy od egzemplarza. Powtórz `+` kilka razy bez zmiany kierunku: narastające odchylenie znacznika ujawni różnicę. Jeśli silnik buczy lub przeskakuje, sprawdź kolejność IN1–IN4 i napięcie na sterowniku, następnie zwiększ `STEP_MS` (np. z 3 do 5 ms). Nie koryguj przełożenia na podstawie prób, w których silnik gubi kroki.

**Ćwiczenie: osobno sprawdź kąt i tempo.** Z wolnym wałem wyślij `+` i zmierz czas ruchu przy `STEP_MS = 3`. Zmień w szkicu tylko `STEP_MS` na `5`, wgraj go ponownie i powtórz próbę. Znacznik powinien pokonać ten sam kąt, ale wolniej: około **20,5 s zamiast 12,3 s**. Arduino nie wydaje polecenia „kręć przez 12 sekund”. Zadaje 4096 półkroków; czas obrotu wynika z odstępu między nimi. Bez czujnika położenia program nie wykryje, że np. zablokowany wał nie wykonał ruchu.

## Elementy drukowane — równolegle z testami

Modele CadQuery i ich założenia: [modele_konstrukcyjne](modele_konstrukcyjne/README.md). Elementy testowe: łoże silnika z podstawką ULN2003, boczny uchwyt IR pod kątem 45° oraz kupony pasowania profilu Arca prowadnicy W-200. Wyniki pomiarów zapisuj w README danego elementu.

**Ustalenia konstrukcyjne v8 (2026-12-02), zespół [naped_przedni](modele_konstrukcyjne/naped_przedni/README.md).** Zastępują v7 z 2026-11-29; historia zmian jest w README zespołu.

- **Dlaczego v8.** Kupiona prowadnica ma jaskółkę Arca **u góry** (profil 38 × 14 mm: jaskółka + 9,1 mm korpusu), a od spodu przykręconą kostkę statywową 38 mm. Aparat, prowadnica i napęd jeżdżą razem; nieruchome są tylko kostka i głowica statywu. Obudowa v7 leżałaby nad prowadnicą, w kadrze. Oś silnika v7 była za wysoko: łożysko Ø9 śruby jest 0,5 mm nad spodem profilu (oś śruby Z −9 od góry jaskółki). Wydruk v7 (dysza 1,0) wchodził na jaskółkę tylko na ok. 1 cm.
- **Wybrany układ — wariant 1.** Wszystko jest w jednym zespole na przednim końcu prowadnicy (od strony obiektywu). Płyta 5 mm leży na górze jaskółki i jest jednocześnie pokrywą obudowy. Obudowa wisi pod płytą **przed czołem prowadnicy** (wysięg 110 mm), więc ponad płytę nic nie wystaje, a kostka statywowa ma pełny zakres ruchu. Szkic wariantów: `szkice/wariant1.png`, przekroje modelu: `szkice/widoki_v8.png`.
- **Arca.** Szczęki obejmują jaskółkę od dołu: pionowy pas 1,9 mm i warga 2 mm pod skos 45°, pod wargą odsunięte od korpusu. Luz `arca_fit` = 0,5. Blokada M4 w lewej szczęce, nakrętka w kieszeni. Palce oporowe opierają się o czoło prowadnicy po bokach sprzęgła. Szczęki drukować dyszą 0,4–0,6 i sprawdzić pasowanie.
- **Silnik.** Ściana silnika 28 mm przed czołem prowadnicy, oś wałka współosiowo ze śrubą (Z −9), korpus w dół, regulacja ±1,5 mm w owalach. Sprzęgło 5 × 4 mm (Ø19 × 25) jest odkryte między prowadnicą a obudową; śruby sprzęgła dostępne od spodu. Pod sprzęgłem w skrajnym przednim położeniu jest zacisk głowicy — luz domyślnie tylko 0,5 mm (ZMIERZ).
- **Elektronika.** ULN2003 wisi pod pokrywą elementami w dół (4 × M3 × 16 stożkowe od góry płyty). Arduino leży na dnie (3 × M3 × 12 od spodu + kołek przy D8–D13), USB-C i DC Arduino w przedniej ścianie. Przetwornica **Joy-IT SBC-Buck02** stoi pionowo na przedniej ścianie (3 × M3 × 12 od zewnątrz), zacisk po prawej. Gniazdo DC 5,5/2,1 panelowe w lewej ścianie. Obudowę wyznacza wysokość wtyków ULN2003 (`uln_parts` 20 mm): korpus 68 × 88 × 64 mm (z uszami 84 × 98), 4 wkręty do PLA przez płytę.
- **Zasilanie** bez zmian: źródło 9–24 V (np. 12 V) do gniazda DC → przetwornica (5 V dla silnika i IR) i VIN Arduino; masy wspólne; wyjście 5 V przetwornicy nie łączy się z pinem 5V Arduino.
- **IR.** Osobny uchwyt usunięty. Płytka Adafruit 5990 jest na zewnątrz prawej ściany obudowy (strona gripu a6000 i a7 II), na tulejach 3 mm, 2 × M2,5 × 12 z nakrętkami nylonowymi. Dioda boczna D5 świeci do tyłu pod 27° nad płaszczyzną prowadnicy, obok nosidła aparatu. Odchyłka od kierunku na czujnik pilota: a6000 5,1° (196 mm), a7 II 5,8° (201 mm) — przy szacowanych położeniach czujników. Kabel JST wchodzi do obudowy przepustem Ø7.
- **Kontrola.** Obie części to pojedyncze poprawne bryły; `zlozenie_podglad.py` nie wykazuje kolizji z atrapami (prowadnica, statyw, silnik, sprzęgło, płytki, wtyki, aparaty).
- **Wymiary.** Domyślne; korekta po pomiarach i wydrukach próbnych. Lista ZMIERZ jest w README zespołu (najważniejsze: profil jaskółki, czop śruby, zacisk głowicy statywu, czujniki pilota).
- **Otwarte.** Źródło zasilania w terenie (akumulator 12 V albo powerbank USB-C PD z kablem-wyzwalaczem 12 V) i miejsce na krańcówki.

**Sprawdzone mocowanie Arca — wzorzec do przeniesienia (wydruk v8 `baza_napedu_20261202_220745.stl`, przymiarka 2026-12-03: pasuje idealnie).** Te wartości kopiować bez zmian do kolejnych wersji i innych projektów na jaskółkę Arca 38 mm. Profil liczy `arca_slot_profile()`, szczęki buduje `build_base()` w `naped_model.py`.

- **Jaskółka W-200:** szerokość 38, pionowy pas 1,9 pod górną płaszczyzną, niżej skos 45° na 3 mm w głąb (do ±16), razem 4,9; korpus 9,1 (profil 38 × 14).
- **Szczęki od dołu:** warga obejmuje 2,0 mm skosu (`lip_cover`), pionowe czoło wargi 0,5 (`lip_flat`), spód wargi min. 0,5 nad korpusem (`lip_body_gap`); luz łączny rowka 0,5 (`arca_fit`), pod wargą szczęki odsunięte od korpusu o 0,6 (`jaw_relief`); szczęki 9 mm w dół od Z 0, długość rowka 60.
- **Płyta i szczęki:** płyta 5 mm leży na górnej płaszczyźnie jaskółki; prawa szczęka do X +24, lewa do X −30 (grubsza, na blokadę).
- **Blokada:** M4 w lewej szczęce, Y −25 od czoła, Z −1 (dociska pionowy pas); otwór 4,4; kieszeń nakrętki 7,3 pod klucz × 3,5, otwarta od spodu szczęki.
- **Ograniczniki:** palce oporowe o czoło prowadnicy, Y 0…3, |X| 11,5…22, 10 mm w dół.
- **Druk:** płyta na stole (obrót 180° wokół Y), bez podpór.

**Uwagi z przymiarki wydruku v8 (2026-12-03).** Uwzględnić w każdej kolejnej wersji:

- Współosiowość wałka silnika i śruby prowadnicy — bardzo dobra.
- **Sprzęgło 25 mm:** 4-milimetrowa ściana silnika skraca wałek. Wałek (10 mm od czoła korpusu) kończy się w Y 22, więc w sprzęgle (Y 2,5…27,5) jest tylko ok. **5,5 mm** wałka silnika (czop śruby ok. 9,5 mm). Powinno wystarczyć — użytkownik sprawdzi po zamontowaniu sprzęgła. Jeśli nie: pogłębienie Ø21 × 2 w ścianie od strony sprzęgła (+2 mm) i sprawdzenie, gdzie wypada śruba sprzęgła względem spłaszczenia wałka.
- **ULN2003** wypadł tuż przy silniku (`uln_motor_gap` 2 mm) i trudno go przykręcić. Zostawiać min. 10 mm dostępu na narzędzie; płytki mocować do dna/półek, nie przy silniku.
- **Przetwornica:** zacisk śrubowy jest od strony podwójnych otworów (`buck_holes` x 3,9). Przewody są przykręcane, może to być wiązka kilku przewodów, a w v8 przed zaciskiem jest tylko 1,5 mm. Rezerwować **min. 20–25 mm wolnej strefy przed zaciskiem**.
- Spód aparatu (stopki) jest **23 mm** nad górą jaskółki (pomiar; model miał 24).
- Starych STL nie usuwamy — mają datę w nazwie.

**Wariant 3 „siodło” (propozycja 2026-12-03, do decyzji).** Szkic: [`szkice/wariant3.png`](modele_konstrukcyjne/naped_przedni/szkice/wariant3.png) (`szkic_wariantu3.py`, opisy po angielsku). Obiektyw patrzy w stronę napędu, więc wysięg 110 mm obudowy v8 przeszkadza. Elektronika idzie płasko na prowadnicę i po jej bokach — wszerz, nie w górę.

- **Części:** (1) sprawdzony moduł Arca + ściana silnika bez zmian, płyta skrócona do Y +46 (koniec wzmocnień) i z zakładką 12 mm z tyłu (2 × M3); (2) „siodło”: mostek 5 mm na górze jaskółki za zaciskiem (Y −145…−60) i dwie otwarte kieszenie po bokach prowadnicy, dno Z −13; (3) dwie płaskie pokrywy 2,4 mm, góra Z +12.
- **Wysokości:** nic nie wychodzi ponad +12 (spód aparatu +23, spód obiektywu Ø79 ok. +16,5 w osi prowadnicy). Nad kieszeniami zapas do obiektywu Ø79 ≥ 9,6 mm, nad mostkiem 11,5 mm. Dno kieszeni 6 mm nad zaciskiem głowicy (domyślne −19, ZMIERZ). Dolna krawędź kadru (ob. 30 mm, APS-C) w Y 51 ok. +14 — poza kadrem.
- **Lewa kieszeń (X −79…−19,5, Y −145…−60):** Arduino płasko, długim bokiem wzdłuż Y, USB-C do przodu, listwa cyfrowa od strony prowadnicy. Płytka Z −8…−6,4, gniazdo DC Arduino do +4,6. **Wymaga wtyków Dupont kątowych 90°** (góra ok. +5,6); proste sięgają +20.
- **Prawa kieszeń (X 24,5…62, Y −145…+1):** od tyłu przetwornica (zacisk do przodu), strefa przewodów 22,5 mm z gniazdem DC w zewnętrznej ścianie, ULN2003 (Y −73,5…−38,5, daleko od silnika), z przodu płytka IR. Przetwornica i ULN na półkach z oknami w dnie na końcówki THT. **ULN2003 z listwą kątową albo przylutowanymi przewodami** (prosto +10,6 > spód pokrywy +9,6) — ewentualnie lokalne podniesienie pokrywy do +14 nad ULN (nadal ≥ 10 mm pod obiektywem).
- **IR:** płytka w zagłębieniu prawej pokrywy, pochylona 30°, D5 w X 47, Y −28, Z +12. Elewacja: a6000 23,5° (odchyłka 6,5°), a7 II 36,7° (6,7°); wiązka w X 45…52 obok obiektywu.
- **Przewody:** taśma przez kanał w spodzie mostka (Y −92…−78); kabel silnika (JST XH) do przodu prawej kieszeni.
- **Bilans:** wysięg przed prowadnicę ok. 51 mm (tylko silnik) zamiast 110; szerokość ok. 141 mm (a7 II 127); 4 części drukowane zamiast 2; asymetria masy. Wolna strefa przy blokadzie M4 (X < −30, Y −60…0) zostaje.
- **Do zmierzenia przed CAD:** wysokość osi i średnice obiektywów, góra zacisku głowicy i pokrętło, wysokość ULN2003 z wtykami, długość nosidła aparatu (kieszenie kończą się w Y −145).
- **Ocena (2026-12-03):** po obejrzeniu szkicu wariant uznany za nieporęczny — zamiast niego wariant 4 „L”.

**Wariant 4 „L” (propozycja 2026-12-03, do decyzji).** Szkic: [`szkice/wariant4.png`](modele_konstrukcyjne/naped_przedni/szkice/wariant4.png) (`szkic_wariantu4.py`, opisy po angielsku). To wariant 1 / v8, ale elektronika jest obrócona do pionu pod silnikiem. Krótszy, poziomy odcinek „L” to zacisk Arca i silnik. Dłuższy, pionowy odcinek to obudowa z płytkami ustawionymi w poprzek prowadnicy (płaszczyzny X–Z), więc jak najmniej wchodzi w pole widzenia obiektywu.

- **Części:**
  1. Sprawdzony moduł Arca + ściana silnika, bez zmian. Płyta jest tylko skrócona do Y 58,5 i jest zarazem górą obudowy (4 × M3 od góry).
  2. Obudowa:
     - górna część Y 24…58,5, od płyty w dół;
     - dolna tylna część od Y 10, ze stropem Z −26 pod sprzęgłem i ścianą silnika;
     - dno Z −110,4, szerokość 71,8 (wnętrze ±33,5).
  3. Zdejmowana przednia pokrywa 2,4 mm.

  Śruby sprzęgła zostają dostępne z boku (Y 0…24).
- **Warstwa 1 — tylna ściana (Y 12,4):**
  - Arduino elementami do przodu, USB-C w dół przez otwór w dnie.
  - Płytka Y 15,4…17, Z −105…−36,4, mocowana 4 × M3 przez tylną ścianę (łby wpuszczone, za ścianą jest zacisk głowicy).
  - **Wymaga wtyków Dupont 90°** — sięgają do Y 29.
- **Szczelina na przewody:** 6 mm (Y 29…35).
- **Warstwa 2 — przednia pokrywa:** płytki Y 51…52,6, elementami do tyłu.
  - ULN2003: X −2…33, Z −72…−40, 5,5 mm pod puszką przewodu silnika. **Wymaga listwy kątowej albo przylutowanych przewodów** — prosta listwa sięga Y 31 i koliduje z wtykami Arduino.
  - Przetwornica: X −13…33, Z −106…−75, zacisk po lewej, a przed nim strefa przewodów 20,5 mm (X −33,5…−13).
  - Wolne pole X −33,5…−2, Z −72…−40 (obok korpusu gniazda DC) na złączki i gwiazdę GND.
  - Obie płytki przykręca się od zewnątrz pokrywy, na stole. Przetwornicę trzeba okablować przed zamknięciem obudowy. To rozwiązuje uwagę z przymiarki o ULN2003 przy silniku.
- **Gniazdo DC:** w lewej ścianie, Y 44, Z −52.
- **IR:** jak w v8, na zewnątrz prawej ściany (o 2 mm dalej), pochylenie 27°.
  - D5: X 41, Y 29,3, Z −8,1.
  - Elewacja: a6000 22,2° (odchyłka 4,8°), a7 II 31,5° (odchyłka 4,5°).
- **Bilans:**
  - Wysięg przed prowadnicę ok. 58,5 mm (v8 110, wariant 3 51).
  - Nic nie wychodzi ponad płytę (+5). Przedni narożnik jest 7 mm pod dolną krawędzią kadru (ob. 30 mm, APS-C); narożnik v8 był w kadrze.
  - Szerokość 72 (z IR ok. 78). Odcinki „L” są zbliżone: pionowy ok. 115, poziomy ok. 118. 3 części drukowane.
- **Minusy:**
  - Dno jest −110,4 pod górą jaskółki (v8 −63,6), więc oś obiektywu musi być ≥ ok. 166 mm nad stołem pod zestawem.
  - Tylna ściana jest tylko 5,5 mm przed zaciskiem głowicy w skrajnym przednim położeniu.
  - Przechył obiektywem w dół może być ograniczony.
- **Demontaż:** zdjąć pokrywę, odkręcić 4 × M3 od góry płyty i wysunąć obudowę w dół.
- **Do zmierzenia przed CAD:**
  - głowica statywu z pokrętłami w skrajnym przednim położeniu (także przy przechyle w dół);
  - wysokość ULN2003 z wtykami;
  - wyjście kabla 28BYJ-48;
  - wtyk USB-C (otwór w dnie).
- **Decyzja:** zastąpiony wariantem 4b (wtyki 90° odpadają — poniżej).

**Wariant 4b „L” z prostymi wtykami (wybrany 2026-12-03).** Szkic: [`szkice/wariant4b.png`](modele_konstrukcyjne/naped_przedni/szkice/wariant4b.png) (`szkic_wariantu4b.py`, opisy po angielsku). Wtyki Dupont 90° odpadają, bo przewody do IR i do ULN2003 są już zrobione z prostymi wtykami. Proste wtyki na Arduino sięgają Y 43,5 (22,5 + 4 na zgięcie), więc nie mieszczą się w szczelinie wariantu 4. Rozwiązanie: obudowa szersza o 8 mm (tylko w lewo), a płytki przesunięte względem siebie w poprzek prowadnicy, żeby wtyki Arduino przechodziły obok płytek przednich.

- **Bez zmian względem wariantu 4:** moduł Arca, wysięg 58,5, dno Z −110,4, przedni narożnik 7 mm pod kadrem, prawa ściana (X 33,5 / 35,9), więc IR dokładnie jak w v8 (pochylenie 27°, odchyłka ok. 5°). 3 części drukowane.
- **Obudowa:** X −43,9…35,9 (szerokość 79,8, z IR ok. 86). Płyta poszerzona w lewo tylko nad obudową (Y 24…58,5); część z zaciskiem Arca zostaje ±35,9.
- **Warstwa 1 — Arduino przy prawej ścianie:** X −20,8…32,5.
  - Listwa cyfrowa X 30: proste wtyki D3, D8…D11 (Z −72,5…−47,6) do Y 43,5 w wolnym pasie 6,8 mm obok płytek przednich.
  - Listwa zasilania X −18,3: proste wtyki 5V/GND/VIN (Z −68,4…−58,3) nad przetwornicą (jej elementy od Y 35).
  - Każdy potrzebny pin przyjmie prosty wtyk.
- **Warstwa 2 — pokrywa, płytki przesunięte w lewo (X ≤ 26,7):**
  - ULN2003 X −8,3…26,7 z prostą listwą (czoło Y 31, elementy Arduino do Y 25,5);
  - przetwornica X −19,3…26,7, zacisk po lewej, strefa przewodów ok. 22 mm (X −41,5…−19,3) na wiązkę.
- **Gniazdo DC:** lewa ściana, Y 44, Z −50.
- **Alternatywa bez poszerzania:** szerokość 72, warstwy zwrócone elementami do siebie → pokrywa przy Y ok. 77; przedni narożnik tylko ok. 2 mm pod kadrem.
- **Do zmierzenia:** jak w wariancie 4, plus długość wtyku Dupont (przyjęto 22,5 + 4) i wysokość ULN2003 z prostymi wtykami (przyjęto 20).
- **Realizacja v9 (2026-12-03):** wybrany wariant 4b jest [modelem CadQuery](modele_konstrukcyjne/naped_przedni/naped_v9.py). Baza używa wspólnej ze sprawdzonym v8 geometrii szczęk, ograniczników, blokady M4 i ściany silnika. Korpus przykręcany od dołu (śruby od góry), osobna pokrywa z ULN i przetwornicą przykręcana od przodu. Na Arduino zastosowano trzy śruby + kołek przy D8 zamiast czwartej nakrętki. [Instrukcja montażu](modele_konstrukcyjne/naped_przedni/README.md), [trzy datowane STL v9](modele_konstrukcyjne/stl/). Przyjęto wymiary prostych wtyków ze szkicu bez czekania na pomiar; zamknięcie pokrywy, chwyt wałka w sprzęgle i prześwit przy głowicy sprawdzić na wydruku.
- **Silnik wpuszczony w ścianę (decyzja 2026-12-04, v9).** Powód: gruba ściana zasłaniała część wałka, a w sprzęgle było tylko ok. 5,5 mm. Pogłębienie odrzucono, bo też skraca osadzenie sprzęgła. Pomiary: sprzęgło Ø18,5 × 24,5; tuleja wałka Ø9 × 1,5; przy wałkach wsuniętych do oporu płaszczyzna uszu jest 26 mm od czoła prowadnicy.
  - Korpus przechodzi przez wycięcie U w ścianie, otwarte w dół (druk bez mostków, silnik wsuwany od dołu). Stalowe uszy przykręca się do ściany **od strony sprzęgła**.
  - Płaszczyzna uszu w Y 27 = 1,5 + 24,5 + 1 mm luzu osiowego (przyjęto 0,5 + 0,5 łącznie — `coupler_play` w `naped_v9.py`). W sprzęgle jest 8 mm wałka silnika (cały odcinek ponad tuleją) i 11,5 mm czopu śruby.
  - M3 × 8: łby przy sprzęgle, nakrętki za ścianą. Uskoki przy nogach ściany blokują obrót nakrętek (brak dostępu klucza między korpusem a żebrem); regulacja ±1,5 mm w Z pozostaje.
  - Uskok korpusu obudowy przesunięty do Y 23,6 (1 mm do czoła silnika), luz sprzęgło ↔ zacisk głowicy 0,75 mm.
  - Szczęki Arca bez zmian (`add_arca_mount`); ściana v8 zostaje w `naped_model.py` do odtworzenia v8. Podgląd: [`szkice/widok_silnika_v9.png`](modele_konstrukcyjne/naped_przedni/szkice/widok_silnika_v9.png). Nowe STL: `*_v9_20261204_1806*.stl`.
  - Do sprawdzenia na wydruku: grubość uszu (przyjęto 1 mm), luz nakrętki przy uskoku (0,25 mm), dostęp kluczem do łbów po założeniu na prowadnicę.
- **Śruby nylonowe i blokada M5 (decyzja 2026-12-05, v9).** Wszędzie nylonowe śruby krzyżowe z łbem soczewkowym (DIN 7985 / ISO 7045) — [lista](modele_konstrukcyjne/naped_przedni/SRUBY.md): 11 × M3 × 10, 7 × M3 × 12, 2 × M3 × 8, 2 × M2,5 × 12, 1 × M5 × 20, nakrętki do każdej.
  - Pogłębienia stożkowe usunięte; w płycie bazy wybrania Ø6,6 × 2,7, łby nie wystają ponad płytę. Łby Arduino wystają 2,4 mm z tylnej ściany (do zacisku głowicy zostaje 3,1 mm).
  - Nylon nie wkręci się w PLA, więc łączniki korpusu (baza ↔ korpus, pokrywa ↔ korpus) mają kieszenie na nakrętki M3 (wybór użytkownika zamiast wtopek i gwintu w PLA).
  - Blokada Arca M5 × 20, bo M4 dłuższych niż 15 mm brak. Kieszeń nakrętki M5 ma 8,3 mm między płaskimi bokami × 4,5 mm grubości (zamiast v8: 7,3 × 3,5) i zostawia 1 mm materiału pod górą płyty. Sprawdzone w modelu i STL `baza_napedu_v9_20261205_221031.stl`; v8 zachowuje kieszeń M4.
  - Wkręcanie uszu silnika po nasunięciu na prowadnicę wymaga krótkiego wkrętaka kątowego PH1 (ok. 24 mm między czołem prowadnicy a łbem). Podgląd: [`szkice/widok_sruby_v9.png`](modele_konstrukcyjne/naped_przedni/szkice/widok_sruby_v9.png). STL: `*_v9_20261205_1601*.stl`.
  - Korpus drukowany na płasko, tylną ścianą na stole (decyzja 2026-12-05). Dwa prawe łączniki bazy przy IR połączone w jeden blok, bo w szczelinie 1,1 mm nie zmieściłaby się podpora (`pad_merge_gap` = 5 mm). STL korpusu: `obudowa_elektroniki_v9_20261205_161537.stl`.
  - Niepełna osłona płytki IR przed uderzeniem (decyzja 2026-12-05): daszek na płycie bazy (lico X 47,5, 2 mm za JST i śrubami) i żebro pod dolną krawędzią płytki na korpusie, od strony D5 ścięte 45° (druk bez podpór). Lico płytki z nakrętkami, D5 i kabel JST otwarte; wiązka D5 wolna do 76°. Podgląd: [`szkice/widok_oslony_ir_v9.png`](modele_konstrukcyjne/naped_przedni/szkice/widok_oslony_ir_v9.png). STL: `baza_napedu_v9_20261205_202047.stl`, `obudowa_elektroniki_v9_20261205_202051.stl`.
  - Osłona IR wzmocniona (decyzja 2026-12-05): żebro na korpusie z trójkątną podporą od spodu; na bazie klin w narożniku (ściana – daszek – górna krawędź płytki) i pionowy pasek 8 × 2 przed środkiem płytki z okienkiem Ø5 na odbiornik (może się kiedyś przydać). Klin i pasek są na bazie, bo korpus drukowany tyłem na stole nie zrobiłby ich bez podpór; pasek opiera się o czoło żebra (cofnięte pod nim, luz 0,4), więc korpus z płytką dalej nasuwa się od dołu. Lico osłony w X 48,6, bo płytka z elementami ma 7,2 mm (Mouser). Podgląd jak wyżej. STL: `baza_napedu_v9_20261205_210422.stl`, `obudowa_elektroniki_v9_20261205_210426.stl`.
  - Boczna obudowa IR zamiast osłony (decyzja 2026-12-05): prosty tunel z boku korpusu na całej długości, bez skosów 45° — gruba ściana zewnętrzna X 46,6…54,1 z okienkiem Ø6→10 nad odbiornikiem i dwoma otworami Ø6 na wkrętak, dno Z −40, dach z płyty bazy (wycięcie nad wiązką D5, tył otwarty). Płytki nie obniżamy (wybór użytkownika): śruby do bazy w pogrubionej ścianie zamiast pod płytką, szerokość 98 mm. M2,5 × 12 wkręcane z zewnątrz, nakrętki w gniazdach w korpusie; 2 × M3 × 10 tunel ↔ baza zastępują prawe łączniki (i ich scalenie). Tuleje płytki okrągłe — łza była pod druk dnem na stole. STL: `baza_napedu_v9_20261205_221031.stl`, `obudowa_elektroniki_v9_20261205_221035.stl`.

  - Wzmocnienie nasady tunelu IR (decyzja 2026-12-05): ciągły klin 6 × 6 mm pod dnem przy ścianie korpusu, aby ograniczyć ryzyko ułamania podczas montażu przed przykręceniem bazy. Wysokość styku rośnie z 2,4 do 8,4 mm, bez zmiany wnętrza tunelu, przepustu kabla i gabarytów. Druk tyłem na stole bez dodatkowych podpór. Nowy STL korpusu: `obudowa_elektroniki_v9_20261205_223113.stl`; baza i pokrywa bez zmian.

## 3. Od obrotu do serii zdjęć

| Etap | Co zrobić i po czym poznać, że można przejść dalej |
|---|---|
| Mechanika | Zamocuj napęd współosiowo ze śrubą. Zmierz użyteczny zakres szyny i dodaj krańcówki na obu końcach. Sprawdź zatrzymanie bez aparatu, potem w poziomie z obciążeniem zastępczym. 28BYJ-48 to napęd testowy; o jego przydatności zdecyduje powtarzalność pod obciążeniem. |
| Kalibracja | Dojedź do początku pomiaru zawsze z tej samej strony, by skasować luz. Wykonaj znaną liczbę półkroków i zmierz dłuższy przesuw: `półkroki/mm = zadane półkroki / zmierzone mm`. Dla zdjęcia o indeksie `i = 0…N−1` celuj w `round(i × odstęp_mm × półkroki/mm)` względem początku. Dzięki temu błąd zaokrąglenia nie narasta z każdym zdjęciem. |
| Sekwencja | Ustaw pierwszą pozycję, odczekaj na wygaszenie drgań (na początek 0,5–1 s), wyślij sprawdzoną serię IR i odczekaj czas ekspozycji **plus** zapas na zapis. Dopiero potem przesuń do kolejnej pozycji. Dla `N` zdjęć wykonaj `N−1` przesunięć; po ostatnim zdjęciu nie ruszaj wózka. |
| Odbiór | Zacznij od `N = 1` (bez ruchu), potem np. 5 zdjęć co 0,2 mm (łączny przesuw 0,8 mm). Porównaj licznik zdjęć i zmierz przesuw. Na skośnej podziałce sprawdź, czy kolejne ostre obszary zachodzą na siebie. Dobierz odstęp do powiększenia i głębi ostrości, nie do nominalnej rozdzielczości silnika. |

## 4. Sterowanie z telefonu — przykłady A i B

**UNO R4 WiFi udostępnia własną sieć i stronę bez routera i internetu.** Przygotowane 2026-11-30 dwa osobno wgrywane przykłady: [A — ruch ręczny i IR](wifi_A_reczne/wifi_A_reczne.ino) oraz [B — seria zdjęć](wifi_B_seria/wifi_B_seria.ino). Instalacja wspólnej biblioteki, hasło, połączenie telefonu, okablowanie STOP/krańcówek i ograniczenia: **[WIFI.md](WIFI.md)**. Kompilacja i wgrywanie: [KOMENDY.md](KOMENDY.md).

A steruje rzeczywistym silnikiem w półkrokach i wysyła pojedyncze próby IR. Po ruchu zwalnia cewki; brak odczytu statusu przez 3 s przerywa ruch. B przyjmuje **liczbę zdjęć, odstęp w mm, stabilizację i czas na ekspozycję/zapis**; pokazuje przesuw `(N−1) × odstęp`, sprawdza zakres i wykonuje `N−1` ruchów. Domyślnie działa wyłącznie w symulacji. Rzeczywista praca B wymaga wpisania kalibracji i zakresu, ustalenia zera oraz podłączenia krańcówek NC do D4/D5. STOP NO jest na D2, dotychczasowe piny D3 i D8–D11 bez zmian.

B odmierza serię lokalnie także bez telefonu, a odświeżenie strony tylko odczytuje stan. Po serii trzyma cewki; STOP zwalnia je i unieważnia zero. Stabilizacja/zapis nie blokują pętli, lecz pojedyncza ramka IR i komunikacja WiFiS3 mogą opóźniać obsługę wejść. Przed zamontowaniem aparatu sprawdź przerwanie podczas ruchu, stabilizacji i ekspozycji. Fizyczne odcięcie zasilania nie może zależeć od Wi-Fi ani od poprawnej pracy programu.

**Do zapisania po próbach:** liczba ramek i odległość IR: ___; zmierzone półkroki/mm: ___; użyteczny zakres w mm: ___; odstęp między zdjęciami: ___; czas stabilizacji i czas na ekspozycję/zapis: ___.
