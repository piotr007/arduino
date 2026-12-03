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
