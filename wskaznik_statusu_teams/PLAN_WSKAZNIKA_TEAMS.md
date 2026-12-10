# Wskaźnik statusu MS Teams (LED + przyciski) — plan

Urządzenie na mikrokontrolerze, które **pokazuje status** (zielony / żółty / czerwony) i — opcjonalnie — pozwala go **zmieniać przyciskami**. Główny problem: po powrocie z przerwy zapominam przełączyć status i wyglądam na niedostępnego.

**Aktualny kierunek (2026-12-10):** 3 LED + 3 przyciski + klawiatura USB HID wysyłająca do Teams polecenia statusu. Bez odczytu statusu, przy świadomie wąskich założeniach (2.1). Płytka: **Raspberry Pi Pico** (rekomendacja, 6.1) podłączona do hosta i **przekazana do maszyny wirtualnej** VirtualBox (6.2). Sekwencja: 5.3, etapy: 7.

Legenda: ✅ sprawdzone w dokumentacji (2026-12-10) · ❓ do sprawdzenia eksperymentem · 💡 pomysł · ☐ do zrobienia.

**Plik jest żywym dokumentem** — każde ustalenie i pomysł zapisujemy tutaj (sekcja 1 = dziennik ustaleń).

## 1. Dziennik ustaleń

| Data | Ustalenie |
|---|---|
| 2026-12-10 | Cel: **sygnalizacja** statusu trzema LED (zielony, żółty, czerwony). Priorytet to **informacja o statusie**, nie wygoda. |
| 2026-12-10 | Zmiana statusu przyciskami jest **opcjonalna**; dopuszczalna wersja „na zaufanie” (bez synchronizacji). Można z niej całkiem zrezygnować. |
| 2026-12-10 | Plan i prace w osobnym katalogu `wskaznik_statusu_teams/`. Etap: **rozpoznanie możliwości** (jeszcze bez wyboru sprzętu i architektury). |
| 2026-12-10 | Rozpoznanie: synchronizacja ze statusem Teams **nie musi** zależeć od klienta (przeglądarka/desktop) — da się ją zrobić przez Microsoft Graph (sekcja 4). Trudność leży w **logowaniu i zgodach w tenancie**, nie w przeglądarce. |
| 2026-12-10 | Lokalne API Teams (port 8124) **odpada** — Microsoft wycofał je 30.06.2026 (MC1266901). |
| 2026-12-10 | **Rozważany kierunek:** mikrokontroler (np. Raspberry Pi Pico) jako klawiatura USB HID tłumaczy przycisk na sekwencję klawiszy zmieniającą status w Teams w przeglądarce. Analiza: sekcja 5.3. Największy problem to **fokus na oknie Teams**. |
| 2026-12-10 | **Test potwierdzony** (Windows 11 w maszynie wirtualnej, Teams w przeglądarce): polecenia `/…` w pasku wyszukiwania (`Ctrl+Alt+E`) działają. **Skrót trzeba trzymać ok. 1 s**; krótkie naciśnięcie nie działa. Rozważane czyszczenie paska `Ctrl+A` + `Del` — **odrzucone** (wiersz niżej). |
| 2026-12-10 | **Decyzja: urządzenie niczego nie kasuje.** Sekwencja bez `Ctrl+A`, `Del`, `Backspace`, `Ctrl+X`. Tekst pozostały w pasku wyszukiwania może zepsuć polecenie — akceptujemy. |
| 2026-12-10 | **Decyzja: świadomie wąskie założenia wejściowe** (2.1): maszyna wirtualna Windows 11 ze stale otwartym tylko Teams w przeglądarce; **fokus na oknie Teams zakładamy**, urządzenie go nie ustawia ani nie sprawdza. Urządzenie **tylko emituje klawisze, nie odczytuje statusu**; LED = ostatnio wybrany status. To nie jest rozwiązanie elastyczne — wiemy o tym. |
| 2026-12-10 | **Wybrany kierunek: W1 + W4** (LED + przyciski + klawiatura USB HID). Odczyt statusu (Graph, W2/W3) poza zakresem; opis zostaje jako alternatywa. Zastępuje wcześniejszą propozycję etapów z Graph (sekcja 7). |
| 2026-12-10 | **Podłączenie:** płytka po USB do hosta (Ubuntu MATE, VirtualBox 7.0.16, maszyna `win11pro`) i **przekazana do maszyny wirtualnej** (USB passthrough). Windows widzi ją jako zwykłą klawiaturę USB; klawisze trafiają do maszyny wirtualnej niezależnie od okna aktywnego na hoście. Sprawdzone na hoście: kontroler xHCI włączony, przekazywanie już działa (filtr dla Poly Sync 10). Szczegóły: 6.2. |
| 2026-12-10 | **Rekomendacja płytki: Raspberry Pi Pico** (RP2040, bez Wi-Fi), ok. 23 zł (Botland, 12.2026). Uzasadnienie: 6.1. ❓ Do potwierdzenia przy zakupie. |
| 2026-12-10 | ⚠️ **Nowe ryzyko: ekran blokady Windows.** Jeśli maszyna wirtualna zablokuje się w czasie przerwy, sekwencja trafi w pole hasła lub PIN, a `Enter` będzie nieudaną próbą logowania (2.1 pkt 7, pytanie 9). |

## 2. Cel i założenia

- 3 LED: zielony, żółty, czerwony; 3 przyciski o tych samych kolorach.
- Wciśnięcie przycisku zapala odpowiedni LED i wysyła do Teams sekwencję klawiszy zmieniającą status (5.3).
- LED pokazuje **status zadeklarowany** (ostatni wybór), nie odczytany z Teams. Rozjazd z Teams (np. Teams sam ustawi „W spotkaniu” albo „Away”) jest akceptowany.
- Do ustalenia: gdzie stoi urządzenie (przy komputerze czy widoczne dla innych) — sekcja 10.

### 2.1 Założenia wejściowe (świadomie wąskie, 2026-12-10)

Urządzenie ma działać **tylko** w tych warunkach; poza nimi nie gwarantujemy niczego.

1. Środowisko: **maszyna wirtualna Windows 11**, w której stale otwarty jest tylko **Teams w przeglądarce**.
2. **Fokus jest na oknie Teams** (aktywne okno przeglądarki, aktywna karta Teams). Urządzenie fokusu nie ustawia i nie sprawdza.
3. ✅ Płytka podłączona po USB do hosta i **przekazana do maszyny wirtualnej** (VirtualBox, USB passthrough). Windows widzi ją jako klawiaturę USB, a klawisze trafiają do maszyny wirtualnej niezależnie od okna aktywnego na hoście (6.2).
4. **Tylko emisja, bez odczytu.** Urządzenie nie wie, czy status się zmienił.
5. **Urządzenie niczego nie kasuje.** Wysyła wyłącznie: `Esc`, `Ctrl+Alt+E`, znaki polecenia (`/`, litery), `Enter`.
6. Nic nie jest wysyłane samo z siebie (po podłączeniu, resecie, wgraniu szkicu) — tylko po wciśnięciu przycisku.
7. **Windows w maszynie wirtualnej jest odblokowany** (wynika z pkt 2). ⚠️ Na ekranie blokady znaki trafią do pola hasła lub PIN, a `Enter` będzie nieudaną próbą logowania (licznik blokady konta lub PIN Windows Hello). To dokładnie sytuacja „wracam z przerwy” — ❓ czy maszyna wirtualna blokuje się po bezczynności (pytanie 9).

## 3. Mapowanie status Teams → LED (propozycja)

**W wybranym kierunku (bez odczytu)** LED zapala się po wciśnięciu przycisku: 🟢 / 🟡 / 🔴 stały; 💡 żółty po N minutach zaczyna migać jako przypomnienie (sekcja 11). Tabela poniżej dotyczy wariantów z odczytem statusu (Graph, poza zakresem).

Wartości `availability` z Microsoft Graph ✅: `Available`, `Away`, `BeRightBack`, `Busy`, `DoNotDisturb`, `Focusing`, `InACall`, `InAMeeting`, `Offline`, `Presenting`, `PresenceUnknown`.

| Status w Teams | LED | Uwagi |
|---|---|---|
| Available | 🟢 zielony stały | |
| Away, Be right back | 🟡 żółty stały | „Przerwa” |
| Busy, In a call, In a meeting | 🔴 czerwony stały | |
| Do not disturb, Presenting, Focusing | 🔴 czerwony pulsuje | Odróżnia „nie przeszkadzać” od zwykłego zajęcia |
| Offline / Appear offline | wszystkie zgaszone | ❓ może mylić się z odłączonym zasilaniem |
| Brak świeżych danych / błąd | 🟡 miga powoli (lub wszystkie trzy) | Zasada bezpieczeństwa, sekcja 8 |

Przyciski w trybie z zapisywaniem statusu: 🟢 → Available (albo „wyczyść status”, patrz 5.2), 🟡 → Be right back / Away, 🔴 → Busy lub Do not disturb (❓ co wybieramy).

## 4. Źródło statusu — jak urządzenie dowie się, jaki jest status

### 4.1 Tryb ręczny (bez synchronizacji)
Urządzenie samo pamięta ostatni wciśnięty kolor. Zero zależności od Teams, działa od razu. Wada: rozjazd, bo Teams sam zmienia status („W spotkaniu”, „Away” po bezczynności).

### 4.2 Microsoft Graph — `GET /me/presence` ✅ (zalecane do synchronizacji)
Chmurowe API, więc **działa tak samo dla Teams w przeglądarce, PWA i desktopu**.

- Uprawnienie delegowane **`Presence.Read`**, tylko konta **służbowe/szkolne** (konta osobiste Microsoft — nieobsługiwane).
- Limit: 1500 zapytań / 30 s na aplikację i tenant — odpytywanie co 10–30 s w zupełności wystarczy. Powiadomienia (subskrypcje) wymagają publicznego adresu, więc niepotrzebne.
- Logowanie: rejestracja własnej aplikacji w Microsoft Entra jako **klient publiczny**, przepływ **device code** (bez sekretu), zakresy `Presence.Read` + `offline_access` (wg opisu projektów referencyjnych). ❓ Czy tenant pozwala na zgodę użytkownika lub rejestrację aplikacji — **kluczowa niewiadoma** (sekcja 10).

Gdzie uruchomić zapytania:

| Wariant | Opis | Plusy | Minusy |
|---|---|---|---|
| **A. Agent na PC** | Skrypt (np. Python + MSAL) odpytuje Graph i wysyła kolor przez USB/serial | Proste logowanie i token w pliku na PC; płytka może być prosta | PC musi działać; kabel USB |
| **B. Bezpośrednio z płytki Wi-Fi** | Płytka sama loguje się device code i odpytuje Graph | Urządzenie samodzielne, można postawić gdziekolwiek | Obsługa TLS, JSON i odświeżania tokenu na MCU; tokeny w pamięci urządzenia |
| **C. Gotowiec** | Projekty referencyjne lub PresenceLight (poniżej) | Najszybszy start | Zależność od cudzego kodu |

Projekty referencyjne ✅: [toblum/ESPTeamsPresence](https://github.com/toblum/ESPTeamsPresence) (ESP32, device login; **wstrzymany**, autor ostrzega, że wbudowana rejestracja aplikacji może przestać działać — trzeba założyć własną), [gianmarco112/esp32-teams-presence](https://github.com/gianmarco112/esp32-teams-presence) (ESP32, device code, własna aplikacja Entra, `Presence.Read` + `offline_access`), [isaacrlevin/presencelight](https://github.com/isaacrlevin/presencelight) (Windows/Linux/macOS; obsługuje m.in. **dowolne urządzenie sterowane wywołaniem GET/POST** oraz WLED przez serial/web API — możliwy gotowy agent dla naszej płytki).

### 4.3 Lokalne wykrywanie „jestem w rozmowie” (niezależne od Teams)
💡 Agent na PC sprawdza, czy mikrofon/kamera jest używana → czerwony. Działa z każdym klientem, ale to tylko heurystyka (nie zna statusu „Away” ani DND). Dobre jako uzupełnienie. ❓ Sposób zależy od systemu (Linux: PulseAudio/PipeWire, `/dev/video*`; Windows: rejestr zgód na mikrofon).

### 4.4 Odrzucone
- **Lokalne API Teams (`ws://127.0.0.1:8124`)** ✅ wycofane 30.06.2026 ([MC1266901](https://mc.merill.net/message/MC1266901)); ustawienie w Privacy zostało usunięte.
- **Czytanie logów klienta desktop** — nieoficjalne, zmienia się między wersjami; nie dotyczy przeglądarki.

## 5. Zmiana statusu — jak wcisnąć przycisk i zmienić status w Teams

### 5.1 Nic nie zmieniamy (tylko wskaźnik)
Najprostsze. Przyciski mogą wtedy działać wyłącznie jako ręczny wybór koloru lokalnie (tryb 4.1).

### 5.2 Microsoft Graph — status ustawiany przez API ✅
- `POST /users/{id}/presence/setUserPreferredPresence` (uprawnienie delegowane **`Presence.ReadWrite`**; `{id}` = własny GUID z `GET /me`). Wartości: Available, Busy, DoNotDisturb, BeRightBack, Away, Offline.
- Parametr **`expirationDuration`** (ISO 8601, np. `PT30M`). Domyślnie: Busy/DND wygasają po **1 dniu**, pozostałe po **7 dniach**.
- `POST /users/{id}/presence/clearUserPreferredPresence` (ciało `{}`) **usuwa wymuszony status** — Teams wraca do automatyki (aktywność, kalendarz).
- ✅ Wymuszony status ma pierwszeństwo nad stanami sesji (DND > Busy > Available > Away, ale „preferred” przebija wszystkie).
- ✅ Wymuszenie działa, gdy istnieje choć jedna sesja prezencji, np. zalogowany Teams (przeglądarka też). W przeciwnym razie status = Offline.
- ✅ Klient Teams odświeża status w trybie poll, więc zmiana przez Graph może być widoczna **po kilku minutach**.

**Pułapka (ważna):** jeżeli zielony przycisk wymusi `Available` na 7 dni, Teams **przestanie sam przechodzić w „Away”** przy bezczynności — wskaźnik będzie kłamał w drugą stronę. Dlatego propozycja: **zielony = `clearUserPreferredPresence`** (automatyka Teams), żółty = `BeRightBack` z `expirationDuration` (np. `PT30M`), czerwony = `Busy`/`DoNotDisturb` z rozsądnym czasem. ❓ Do sprawdzenia w praktyce.

### 5.3 Makro klawiaturowe USB HID („skrót klawiszowy”)
Urządzenie udaje klawiaturę i wpisuje polecenie w pasku poleceń/wyszukiwania Teams: `/available`, `/busy`, `/dnd`, `/brb`, `/away`, `/offline`, `/reset` ✅ ([lista poleceń](https://support.microsoft.com/en-us/teams/chat/use-commands-in-microsoft-teams)).

- ✅ Polecenia działają w pasku wyszukiwania i polu wiadomości; dokumentacja Microsoftu podaje **tylko Teams desktop**, ale **w przeglądarce działają** (test 2026-12-10, niżej) — to zachowanie nieudokumentowane, więc może się zmienić.
- ✅ **Nie ma** natywnego skrótu klawiszowego zmiany statusu (w tabelach skrótów dla Windows/web brak; jedyne „Set Status…” dotyczą iPada).
- ✅ Skrót do **paska wyszukiwania**: desktop `Ctrl+E`, **przeglądarka `Ctrl+Alt+E`** ([skróty Teams](https://support.microsoft.com/en-au/accessibility/teams/keyboard-shortcuts-for-microsoft-teams)). Wpisujemy w pasku wyszukiwania, **nie w polu wiadomości** — przy trafieniu w złe pole nie wyślemy wiadomości do człowieka.
- ✅ Arduino **UNO R4 WiFi** ma natywną obsługę HID (`Keyboard.h`) — [tutorial](https://docs.arduino.cc/tutorials/uno-r4-wifi/usb-hid/). Raspberry Pi Pico (RP2040) też może być klawiaturą (CircuitPython `adafruit_hid` albo Arduino z TinyUSB) — ❓ do wyboru przy realizacji.
- Plusy: bez rejestracji aplikacji i bez zgody tenanta, bez agenta na PC. Minusy: brak potwierdzenia, kruchość, zależność od klienta.

**Odpowiedź na pytanie „przycisk → sekwencja klawiszy → status w Teams w przeglądarce”: tak, wykonalne — potwierdzone testem (2026-12-10, „Wynik testu” niżej).** Sekwencja dla żółtego przycisku (czasy ❓ do dostrojenia):

1. Założenie: fokus jest na Teams (2.1) — urządzenie go nie ustawia.
2. `Esc` (zamknięcie ewentualnych okienek/menu).
3. `Ctrl+Alt+E` (przeglądarka) lub `Ctrl+E` (desktop) → pasek wyszukiwania. **Kombinację trzymać ~1 s** (stała `HOLD_MS`, start 1000 ms); w teście krótkie naciśnięcie nie działało.
4. Pauza ~300–500 ms, wpisanie `/brb` (lub `/away`), pauza na pojawienie się listy poleceń.
5. `Enter` (❓ czy jeden wystarczy, czy trzeba wybrać polecenie z listy), potem `Esc`.

**Bez kasowania (decyzja 2026-12-10).** Sekwencja nie zawiera `Ctrl+A`, `Del`, `Backspace` ani `Ctrl+X`. Jeśli w pasku wyszukiwania został tekst, polecenie dopisze się za nim i nie zadziała — status się nie zmieni, a urządzenie tego nie wykryje. Akceptujemy to. ❓ Sprawdzić, czy Teams po `Ctrl+Alt+E` sam zaznacza lub czyści poprzedni tekst w pasku.

Mapowanie przycisków: 🟢 `/available` (lub `/reset`, odpowiednik `clearUserPreferredPresence`; ❓), 🟡 `/brb` lub `/away`, 🔴 `/busy` lub `/dnd`.

**Wynik testu (2026-12-10).** Maszyna wirtualna Windows 11 z Teams w przeglądarce — to jest **docelowe środowisko** (2.1), więc wynik jest miarodajny:
- ✅ Sekwencja działa i zmienia status.
- ⚠️ Krótkie naciśnięcie skrótu **nie działa**; trzeba trzymać **ok. 1 s**. Przy takim czasie pasek wyszukiwania otwiera się za każdym razem.
- ❓ Przyczyna niewyjaśniona. Droga klawiszy w teście ręcznym (sprawdzone na hoście): klawiatura hosta → MATE → okno VirtualBox → **emulowana klawiatura PS/2** (`hidkeyboard=ps2kbd`). Klawisz hosta VirtualBox to domyślny prawy `Ctrl`; w gsettings hosta nie ma skrótu `Ctrl+Alt+E`. Płytka przekazana do maszyny wirtualnej omija tę drogę (Windows widzi prawdziwą klawiaturę USB), więc długie trzymanie może być zbędne. Dlatego `HOLD_MS` jest **stałą do dostrojenia**: start 1000 ms, potem próby krótsze.
- ☐ Powtórzyć test z prawdziwym urządzeniem HID (inna droga klawiszy niż test ręczny).
- ❓ Który status przetestowano (`/busy`, `/brb`, `/available`…), czy wystarczył jeden `Enter` i jak wykonano test (ręcznie z klawiatury?) — do dopisania.

**Najtrudniejszy punkt — fokus na właściwym oknie.** HID tylko „naciska klawisze”; nie wie, które okno jest aktywne. **Przy założeniach 2.1 fokus jest założony, nie ustawiany** — tabela zostaje jako notatka na wypadek rozszerzenia poza maszynę wirtualną:

| Sposób | Uwagi |
|---|---|
| Teams jako **osobne okno PWA** („Zainstaluj jako aplikację” w Edge/Chrome) i skrót systemowy | Windows: `Win+N` (N = pozycja aplikacji przypiętej do paska zadań) przełącza/uruchamia przypiętą aplikację — ❓ do sprawdzenia dla PWA. Linux: zależy od środowiska (np. skróty ulubionych w GNOME, własny skrót w KDE) |
| `Alt+Tab` | Zawodny (zależy od kolejności okien) |
| `Ctrl+1…8` | Przełącza karty tylko wewnątrz **już aktywnej** przeglądarki — nie rozwiązuje fokusu |
| Przycisk wysyła sygnał do agenta na PC, który ustawia fokus i sam wpisuje | Wtedy HID jest zbędny; prościej od razu użyć Graph (5.2) |

Zabezpieczenia HID (wybrany kierunek):
- 💡 **Wyłącznik sprzętowy „HID włączony”** (przełącznik/zworka): przy wyłączonym urządzenie zmienia tylko LED i nic nie wpisuje, np. podczas pracy w edytorze.
- 💡 **Długie przyciśnięcie (≥ 0,5 s)** wysyła sekwencję; krótkie tylko zmienia LED — mniej przypadkowych wpisań.
- ✅ Decyzja: sekwencja zaczyna się od `Esc`, **nie zawiera klawiszy kasujących** i trafia do paska wyszukiwania, nie do pola czatu.
- Nic nie jest wysyłane po podłączeniu ani resecie; wciśnięcia w trakcie wysyłania sekwencji są ignorowane.
- Układ klawiatury: HID wysyła kody klawiszy w układzie US; przy układzie „polski programisty” (zgodny z US) `/` i litery się zgadzają, inne układy mogą zmienić znaki — ❓ test.
- Polityka IT: nowe urządzenie USB zgłaszające się jako klawiatura bywa blokowane lub zgłaszane — ❓ zapytać/sprawdzić.

**Hybryda (poza zakresem przy założeniach 2.1 — brak odczytu):** HID do **zapisu**, a **odczyt** statusu z Graph (`Presence.Read`, lżejsze uprawnienie niż `ReadWrite`) do **potwierdzenia**: LED pokazuje rzeczywisty status, a po wciśnięciu miga do czasu zmiany. Gdy tenant zablokuje Graph, zostaje wersja bez potwierdzenia (LED = ostatni wybór).

### 5.4 Natywne „Reset status after” w Teams — rozwiązanie **bez sprzętu** ✅
Ustawiając status (np. „Be right back” albo „Do not disturb”), można wybrać **czas trwania**; po jego upływie Teams sam resetuje status według aktywności, kalendarza i stanu komputera. Czas można ustawić dla każdego statusu **poza Available**. To trafia dokładnie w problem „zapomniałem wrócić”. ☐ Sprawdzić, czy to wystarcza, zanim zainwestujemy w sprzęt — i tak będzie przydatne jako punkt odniesienia.

## 6. Platformy sprzętowe

| Płytka | Wi-Fi | USB HID | Logika | Uwagi |
|---|---|---|---|---|
| **Arduino UNO R4 WiFi** (mamy) | tak | ✅ tak | 5 V; ✅ max **8 mA na pin** | Wbudowana matryca LED 12×8 (💡 licznik/ikona). Pamięć RAM niewielka — Graph bezpośrednio z płytki (4.2-B) możliwy, ale trudniejszy. Używana także w projekcie slidera |
| **Raspberry Pi Pico** (RP2040) — ⭐ rekomendacja | nie | ✅ natywne USB | 3,3 V | ✅ ok. 23 zł (Botland, 12.2026). Uzasadnienie: 6.1 |
| RP2040-Zero (Waveshare i klony) | nie | tak | 3,3 V | Mniejsza, USB-C, wbudowana dioda RGB; klony tańsze, ale jakość bywa różna |
| Arduino Leonardo / Pro Micro (ATmega32U4) | nie | tak | 5 V | Oficjalne `Keyboard.h`; W4 nie wymaga agenta. Klony Pro Micro tanie, ale gniazdo micro-USB jest delikatne, a wersje się różnią (5 V/16 MHz i 3,3 V/8 MHz) |
| ESP32-S3 DevKit | tak | tak (natywne USB) | 3,3 V | Najwięcej gotowych projektów Teams (ESP32); klasyczne ESP32 nie ma natywnego USB HID. Wi-Fi zbędne w W1 + W4 |
| Raspberry Pi Pico W / Pico 2 W | tak | tak | 3,3 V | Wi-Fi ma sens tylko w wariantach z Graph |
| Digispark (ATtiny85) | nie | programowe (V-USB) | 5 V | ⛔ Odradzane: USB emulowane programowo (low-speed), znane problemy z częścią portów USB 3.0; przy przekazywaniu do maszyny wirtualnej dodatkowe ryzyko |
| Arduino UNO R3 | nie | nie (bez przeróbek) | 5 V | Tylko agent przez serial |

### 6.1 Wybór płytki dla W1 + W4 (rekomendacja 2026-12-10)

Kryteria: sprzętowe USB HID, niska cena, Wi-Fi zbędne (nic nie odczytujemy), wgrywanie z hosta przez `arduino-cli`, odporność na zły szkic.

**Raspberry Pi Pico (RP2040)** — wersja **Pico H** (z przylutowanymi goldpinami), jeśli bez lutowania:
- Sprzętowe USB full-speed, zgodne ze standardem; do prostej klawiatury wystarczy każdy kontroler USB maszyny wirtualnej.
- ✅ Pakiet arduino-pico (`rp2040:rp2040`) zawiera `Keyboard.h` o tym samym API co UNO R4 i Leonardo, więc kod jest przenośny. W domyślnym trybie USB płytka zgłasza się jako HID + port szeregowy (do wgrywania i diagnostyki).
- Bootloader w ROM (**BOOTSEL**): złym szkicem nie da się jej „zablokować”. Przytrzymanie BOOTSEL przy podłączaniu → płytka zgłasza się jako dysk `RPI-RP2`.
- 3,3 V — LED przez 330 Ω (sekcja 9).
- Tymczasowo do prototypu etapów 1–2 bez zakupu: **UNO R4 WiFi** (mamy), jeśli slider jej nie potrzebuje.

### 6.2 Przekazanie płytki do maszyny wirtualnej (VirtualBox)

- ✅ Sprawdzone na hoście: VirtualBox 7.0.16, maszyna `win11pro`, kontroler USB 3.0 (xHCI) włączony, użytkownik w grupie `vboxusers`. Przekazywanie już działa (filtr USB dla Poly Sync 10).
- Ręcznie: w oknie maszyny wirtualnej **Urządzenia → USB → [płytka]**. Na stałe: **filtr USB** po VID:PID płytki, wtedy VirtualBox przejmuje ją zaraz po podłączeniu, gdy maszyna działa. ❓ VID:PID odczytać po podłączeniu (`VBoxManage list usbhost`, `KOMENDY.md`).
- Filtr tylko dla trybu szkicu, **nie dla BOOTSEL** (`RPI-RP2` ma inny PID). Wtedy wgrywanie odbywa się na hoście: przytrzymać BOOTSEL przy podłączaniu, skopiować plik `.uf2` na dysk `RPI-RP2`. Automatyczny reset do wgrywania przez port szeregowy działa tylko, gdy płytka jest na hoście.
- Gdy maszyna wirtualna jest wyłączona albo płytka nie jest do niej przekazana, płytka zostaje na hoście i jej klawisze trafią do aktywnego okna w MATE. ⚠️ Wtedy nie wciskać przycisków (sekcja 12; 💡 wyłącznik HID z 5.3).
- ❓ Windows sam zainstaluje sterowniki klawiatury HID i portu szeregowego — potwierdzić przy pierwszym podłączeniu.

## 7. Warianty architektury i rekomendowana kolejność

| Wariant | Opis | Wymaga |
|---|---|---|
| **W1. Samodzielny** | 3 LED + 3 przyciski, ręczny wybór koloru, przypomnienie po przerwie | Tylko płytka |
| **W2. USB + agent PC** | Agent odczytuje status z Graph i steruje LED; przyciski wysyłają żądania zmiany do agenta (5.2) | Aplikacja Entra (`Presence.Read`, opcjonalnie `ReadWrite`) |
| **W3. Wi-Fi samodzielny** | Płytka sama loguje się i odpytuje Graph | Aplikacja Entra, płytka z Wi-Fi |
| **W4. HID** | Przyciski wpisują polecenia `/…` do Teams (sekwencja klawiszy, 5.3) | Fokus na Teams (założony, 2.1), trzymanie skrótu ~1 s; test w Teams web ✅ |

**Wybrany kierunek i kolejność (2026-12-10): W1 + W4.**
- ☐ **Etap 0** — test poleceń `/…` w Teams web w maszynie wirtualnej ✅; płytka: rekomendacja Raspberry Pi Pico (6.1), ☐ zakup; opcjonalnie sprawdzić natywne „Reset status after” (5.4) jako uzupełnienie.
- ☐ **Etap 1 (W1)** — LED + przyciski, ręczny wybór koloru, przypomnienie po przerwie. Bez HID — sam test elektroniki.
- ☐ **Etap 2 (W4)** — przycisk dodatkowo wysyła sekwencję klawiszy (5.3) do Teams w maszynie wirtualnej; płytka przekazana filtrem USB (6.2); dostroić `HOLD_MS` i pauzy.
- ☐ **Etap 3 (opcjonalnie)** — obudowa 3D, dodatki z sekcji 11.
- Poza zakresem przy założeniach 2.1: W2/W3 (Graph). Opis zostaje, gdyby kiedyś odczyt statusu był możliwy.

Dlaczego tak: odczytu statusu nie mamy, a test w docelowej maszynie wirtualnej potwierdził, że polecenia `/…` działają. Etap 1 sprawdza elektronikę bez ryzyka wpisywania czegokolwiek; klawiatura HID dochodzi dopiero w etapie 2.

## 8. Zasady projektowe (niezawodność)

- **LED = status zadeklarowany** (bez odczytu). Urządzenie nie udaje, że zna rzeczywisty status Teams.
- **Bez klawiszy kasujących** (`Ctrl+A`, `Del`, `Backspace`, `Ctrl+X`) — decyzja 2026-12-10.
- **Nic samo z siebie:** żadnych klawiszy po podłączeniu, resecie ani wgraniu szkicu; sekwencja tylko po wciśnięciu przycisku. Wciśnięcia w trakcie wysyłania sekwencji są ignorowane.
- Debounce przycisków 20–50 ms, `INPUT_PULLUP`.
- *(Warianty z odczytem, poza zakresem)* Nie pokazuj nieaktualnego zielonego: brak danych przez ~2 min → żółty miga; po zmianie przez Graph LED miga do potwierdzenia (opóźnienie rzędu minut, 5.2).
- *(Warianty z Graph)* Tokeny i identyfikatory aplikacji **nigdy w repozytorium**: plik konfiguracyjny w `.gitignore` + `config.example`. Refresh token daje dostęp do konta w zakresie nadanych uprawnień.
- *(Warianty z agentem)* Protokół agent ↔ płytka (propozycja): linie ASCII po serialu, np. `S:G` / `S:Y` / `S:R` / `S:D` (DND) / `S:O` (offline) w stronę urządzenia oraz `B:G` / `B:Y` / `B:R` (przyciski) w stronę agenta.

## 9. Elektronika — szkic (propozycja, do weryfikacji)

| Element | Raspberry Pi Pico (rekomendacja) | UNO R4 WiFi (alternatywa) |
|---|---|---|
| LED zielony / żółty / czerwony | GP2 / GP3 / GP4 (piny 4 / 5 / 6) przez **330 Ω** do GND | D2 / D3 / D4 przez **470 Ω** do GND |
| Przyciski 🟢 / 🟡 / 🔴 | GP5 / GP6 / GP7 (piny 7 / 9 / 10) do GND (`INPUT_PULLUP`) | D5 / D6 / D7 do GND (`INPUT_PULLUP`) |
| GND | piny 3 i 8 (obok) | GND |
| Zasilanie | USB z hosta (przekazane do maszyny wirtualnej) | USB z komputera |

- Pico: te same numery GPIO 2–7 co D2–D7 w UNO R4, więc szkic zmienia się minimalnie. Logika 3,3 V: przy LED ~2 V rezystor 330 Ω daje ok. 4 mA (domyślna wydajność wyjścia RP2040 to 4 mA). Wybierać zwykłe diody czerwone, żółte i zielone (~2 V); zielone i niebieskie InGaN (~3 V) przy 3,3 V świecą słabo. ❓ Jasność sprawdzić w teście.

- ✅ Limit R4: **8 mA na pin**. Przy 5 V i LED ~2 V rezystor 470 Ω daje ok. 6,4 mA; **330 Ω dałoby ok. 9 mA — za dużo**. Jaśniejsze diody → tranzystor/ULN2003 zamiast wprost z pinu.
- Zaślepki/kolory: diody 5 mm lub 10 mm; ❓ widoczność przy biurku i z kamery.
- Przydział pinów dotyczy osobnej płytki. Jeśli użyjemy tej samej UNO R4 WiFi co w sliderze, trzeba pamiętać, że D3 = IR, a D8–D11 = silnik krokowy.

## 10. Otwarte pytania (do uzupełnienia)

1. **IT:** czy dopuszczalne jest urządzenie USB zgłaszające się jako klawiatura (w maszynie wirtualnej lub na hoście)? *(Pytania o rejestrację aplikacji i zgody Graph — nieaktualne przy założeniach 2.1.)*
2. **System i klient:** ✅ maszyna wirtualna Windows 11, Teams w przeglądarce (2.1). ❓ Która przeglądarka?
3. **Miejsce urządzenia:** przy komputerze (USB wystarczy) czy w miejscu widocznym dla innych / w innym pomieszczeniu (potrzebne Wi-Fi)?
4. **Statusy:** czy DND ma się różnić od Busy? Jak pokazywać Offline?
5. **Zakres zmiany statusu:** ✅ zmiana przez klawiaturę HID, bez odczytu (2026-12-10).
6. **Płytka:** 💡 rekomendacja Raspberry Pi Pico (6.1). ❓ Potwierdzić i kupić (Pico H, jeśli bez lutowania). UNO R4 WiFi ewentualnie do prototypu.
7. **Przypomnienie po przerwie:** po jakim czasie ma migać żółty (propozycja: 15 min) i czy dodać buzzer?
8. **HID (5.3):** ✅ płytka przekazana do maszyny wirtualnej VirtualBox (6.2). ❓ Jak wykonano test z ~1 s (ręcznie z klawiatury hosta?), który status testowano i czy wystarczył jeden `Enter`? Jaki układ klawiatury w Windows? ✅ Fokus: założony (2.1).
9. **Blokada ekranu:** czy Windows w maszynie wirtualnej blokuje się po bezczynności, np. w czasie przerwy? Jeśli tak, przycisk po powrocie wpisze polecenie w pole hasła lub PIN (2.1 pkt 7). Opcje: wyłączyć blokadę w maszynie wirtualnej albo przyjąć zasadę „najpierw odblokuj, potem przycisk”.

## 11. Pomysły dodatkowe (backlog)

- 💡 **Przypomnienie po przerwie** — żółty miga po N minutach (główny problem użytkownika). Opcjonalnie buzzer.
- 💡 **Automatyczny powrót** — agent wykrywa odblokowanie ekranu/aktywność i wywołuje `clearUserPreferredPresence` (zielony).
- 💡 Czerwony w trakcie rozmowy wykrytej po mikrofonie/kamerze (4.3) jako redundancja.
- 💡 Matryca LED 12×8 na UNO R4 WiFi: ikona statusu, czas od ostatniej zmiany.
- 💡 Obudowa drukowana 3D — wykorzystać przepływ CadQuery z projektu slidera (`slider_fotograficzny/modele_konstrukcyjne`).
- 💡 Wiadomość statusu (`setStatusMessage`) lub kalendarz jako dodatkowe źródło.
- 💡 Integracja z Home Assistant/ESPHome, jeśli pojawi się potrzeba (np. światło przy drzwiach).

## 12. Ryzyka i ograniczenia

- Polityka tenanta może zablokować zgodę lub własną aplikację (4.2); wtedy zostają: tryb ręczny (W1), makra HID (W4), natywne „Reset status after” (5.4).
- Opóźnienie odświeżania w Teams po zmianie przez Graph (kilka minut) ✅.
- Wymuszony status (`preferred`) przesłania automatykę Teams (5.2).
- HID bez odczytu: nieudana zmiana statusu (tekst pozostały w pasku wyszukiwania, inne okno, zmiana UI Teams) przejdzie niezauważona, a LED pokaże wybrany status. Polecenia `/…` w przeglądarce są nieudokumentowane (dokumentacja: tylko desktop). Wymagane trzymanie skrótu ~1 s może się zmienić. Akceptowane w ramach założeń 2.1.
- Ekran blokady Windows: sekwencja trafi w pole hasła lub PIN, a `Enter` to nieudana próba logowania; powtarzane wciśnięcia mogą zablokować konto lub PIN (2.1 pkt 7, pytanie 9).
- Płytka na hoście (maszyna wirtualna wyłączona albo płytka do niej nieprzekazana): klawisze trafią do aktywnego okna w MATE (6.2).
- Projekty referencyjne bywają nieutrzymywane; własna rejestracja aplikacji jest pewniejsza.
- Konta osobiste: Graph presence — niewspierany ✅.

## 13. Pliki i struktura katalogu

```
wskaznik_statusu_teams/
  PLAN_WSKAZNIKA_TEAMS.md   ← ten plik (ustalenia, pomysły, pytania)
  KOMENDY.md                ← kluczowe polecenia z krótkim komentarzem (utworzony 2026-12-10)
  (później) w1_samodzielny/, agent_pc/, modele_konstrukcyjne/
```

## 14. Źródła ✅

- [Graph: Get presence](https://learn.microsoft.com/en-us/graph/api/presence-get?view=graph-rest-1.0) · [setUserPreferredPresence](https://learn.microsoft.com/en-us/graph/api/presence-setuserpreferredpresence?view=graph-rest-1.0) · [clearUserPreferredPresence](https://learn.microsoft.com/en-us/graph/api/presence-clearuserpreferredpresence?view=graph-rest-1.0) · [presence resource](https://learn.microsoft.com/en-us/graph/api/resources/presence?view=graph-rest-1.0)
- [Manage presence state (sesje, pierwszeństwo, opóźnienia)](https://learn.microsoft.com/en-us/graph/cloud-communications-manage-presence-state)
- [arduino-pico: instalacja (arduino-cli)](https://arduino-pico.readthedocs.io/en/latest/install.html) · [arduino-pico: USB i `Keyboard`](https://arduino-pico.readthedocs.io/en/latest/usb.html) · [Botland: RP2040](https://botland.com.pl/k/rp2040) (Pico 22,90 zł, 12.2026)
- [Polecenia w Teams](https://support.microsoft.com/en-us/teams/chat/use-commands-in-microsoft-teams) · [Zmiana statusu i czas trwania](https://support.microsoft.com/en-gb/teams/notifications-settings/change-your-status-in-microsoft-teams)
- [MC1266901 — wycofanie lokalnych API](https://mc.merill.net/message/MC1266901)
- [Arduino UNO R4 WiFi: USB HID](https://docs.arduino.cc/tutorials/uno-r4-wifi/usb-hid/) · [dane techniczne (8 mA/pin)](https://github.com/arduino/docs-content/blob/main/content/hardware/uno/boards/uno-r4-wifi/tech-specs.md)
- Projekty: [ESPTeamsPresence](https://github.com/toblum/ESPTeamsPresence) · [esp32-teams-presence](https://github.com/gianmarco112/esp32-teams-presence) · [PresenceLight](https://github.com/isaacrlevin/presencelight)
