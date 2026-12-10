# Sterowanie sliderem przez Wi-Fi — warianty A i B

Oba przykłady są dla **Arduino UNO R4 WiFi**. Płytka tworzy własną sieć z hasłem, bez routera i internetu. Telefon otwiera stronę zapisaną w Arduino; strona nie pobiera bibliotek ani czcionek z internetu. Wgrywasz **jeden wariant naraz**, zastępując poprzedni szkic.

| Wariant | Szkic | Do czego służy |
|---|---|---|
| **A — ręczny** | [wifi_A_reczne.ino](wifi_A_reczne/wifi_A_reczne.ino) | Ruch `+` / `−` o 1–4096 półkroków, STOP i pojedyncza próba wyzwolenia Sony z 1–5 ramkami IR. Steruje rzeczywistym silnikiem i nadajnikiem. |
| **B — seria** | [wifi_B_seria.ino](wifi_B_seria/wifi_B_seria.ino) | Liczba zdjęć, odstęp w mm, stabilizacja, czas ekspozycji z zapasem na zapis, ramki IR i podgląd całego przesuwu. Domyślnie **symulacja bez ruchu i bez IR**. |

## Wgranie i połączenie

1. Zainstaluj pakiet **Arduino UNO R4 Boards** i bibliotekę **IRremote 4.4.1**. `WiFiS3` jest częścią pakietu płytki.
2. Przykłady współdzielą lokalną bibliotekę [SliderWiFi](libraries/SliderWiFi). Dla Arduino IDE skopiuj cały ten katalog do `libraries` w swoim katalogu szkicownika (jego ścieżka jest w preferencjach IDE), następnie uruchom IDE ponownie. Dla CLI wystarczy `--libraries ./libraries` — gotowe polecenia w [KOMENDY.md](KOMENDY.md).
3. Otwórz wybrany plik `.ino`. Zmień `WIFI_PASSWORD` z `UZUPELNIJ_HASLO` na własne silne hasło: 8–63 drukowalne znaki ASCII. Pozostawienie wzorca blokuje uruchomienie sieci. Nie publikuj pliku z prawdziwym hasłem. Nazwę sieci można zmienić w `WIFI_SSID`.
4. Wybierz **UNO R4 WiFi**, port USB i wgraj szkic. Monitor portu: **115200**. Program nie czeka na otwarcie monitora.
5. Połącz telefon z `Slider-A` albo `Slider-B`. Zgódź się na pozostanie w sieci „bez internetu”; w razie potrzeby wyłącz automatyczne przełączanie telefonu na inną sieć.
6. Wpisz w przeglądarce adres **`http://` wypisany w monitorze** (zwykle `http://192.168.4.1`). To nie HTTPS i nie portal otwierający się automatycznie.

Panel jest przeznaczony do prywatnej sieci urządzenia: każdy, kto zna hasło Wi-Fi, może sterować napędem. Nie wystawiaj go do internetu. Przy błędach uruchomienia AP sprawdź komunikat w monitorze i firmware modułu Wi-Fi narzędziem aktualizacji UNO R4 w Arduino IDE.

## Połączenia

Dotychczasowe piny silnika i IR pozostają bez zmian.

| Element | Pin Arduino | Uwagi |
|---|---|---|
| ULN2003 IN1 / IN2 / IN3 / IN4 | D8 / D9 / D10 / D11 | Silnik 28BYJ-48 **5 V** do gniazda ULN2003. |
| Adafruit 5990 IRout (zielony) | D3 | IRin niepodłączony; Sony SIRC 20 bitów, 40 kHz. |
| Przycisk STOP, styk NO | D2 ↔ GND | `INPUT_PULLUP`: naciśnięcie zwiera do GND. Działa w obu wariantach, także bez telefonu. |
| Krańcówka początku, styk NC | D4 ↔ GND | Wymagana do rzeczywistej pracy B. Normalnie zwarta, otwiera się przy dojeździe. |
| Krańcówka końca, styk NC | D5 ↔ GND | Jak wyżej; przerwany przewód także zatrzymuje B. |
| Zasilanie ULN2003 i IR VIN | Zewnętrzne stabilizowane 5 V | Wspólna masa z Arduino. **Nie zasilać silnika z Arduino.** |

Przewody podłączaj bez zasilania. Na stole Arduino zasilaj przez USB; nie łącz plusa zewnętrznego 5 V z pinem 5V Arduino. Zasilanie całego zespołu przez przetwornicę i VIN opisano w [planie](PLAN_SLIDERA.md). A i symulacja B nie wymagają podłączonych krańcówek; w rzeczywistym B oba wejścia NC muszą być zwarte do masy w roboczej części zakresu. Nie zastępuj krańcówek zworami podczas pracy z mechaniką.

## A — próba ręczna

Zacznij z **wolnym wałem**, bez sprzęgła i aparatu. Wybierz np. 128 półkroków, naciśnij `Ruch +`, następnie `Ruch −`. Znak oznacza kierunek elektryczny; ustal rzeczywisty kierunek jazdy na swoim montażu. 4096 półkroków to nominalnie obrót wału po przekładni, nie kalibracja milimetrów.

Każda komenda ma ograniczoną liczbę kroków. W czasie ruchu lub nadawania IR kolejna komenda jest odrzucana; działa STOP. Ruch kończy się wyłączeniem cewek, więc silnik **nie utrzymuje obciążenia**. Przez 3 sekundy bez odczytu statusu przez panel ruch/nadawanie zostaje przerwane. Uśpienie telefonu lub zamknięcie karty może wywołać taki STOP. To kontrola kontaktu z panelem, nie sprzętowy watchdog.

Przycisk `Wyzwol aparat` wysyła jedną próbę: wybraną liczbę ramek Sony. Ustaw aparat zgodnie z [testem IR](PLAN_SLIDERA.md#1-ile-ramek-ir-daje-jedno-zdjęcie) i zaczekaj na gotowość aparatu przed kolejną próbą. Odebrane polecenie i wysłany IR **nie potwierdzają wykonania zdjęcia**.

## B — automatyczna seria

### Najpierw symulacja

Pozostaw `DRY_RUN = true`. Ani cewki, ani nadajnik IR nie są uruchamiane. Symulacja używa **umownych** 1000 półkroków/mm i 10 mm zakresu — nie są to zmierzone parametry W-200.

Potwierdź ZERO w panelu. Spróbuj 1 zdjęcia, potem 5 zdjęć co 0,2 mm. Drugi przykład wykona wirtualnie 4 przesunięcia, łącznie 0,8 mm. Sprawdź STOP podczas stabilizacji, ruchu i oczekiwania na zapis, a także odświeżenie strony i ponowne połączenie telefonu.

### Włączenie rzeczywistego napędu

W górnej części szkicu ustaw:

| Stała | Co wpisać |
|---|---|
| `MEASURED_STEPS_PER_MM` | Wynik pomiaru: zadane półkroki / zmierzony przesuw w mm, po skasowaniu luzu. Nie samo nominalne przełożenie silnika. |
| `SAFE_TRAVEL_MM` | Zmierzony, bezpieczny zakres od ręcznie ustalonego zera, z marginesem przed końcem szyny. |
| `MOTOR_DIRECTION` | `1` lub `-1`, tak aby dodatni ruch prowadził od zera w głąb tego zakresu. Sprawdź wariantem A. |
| `DRY_RUN` | Dopiero po przygotowaniu mechaniki zmień na `false`. |

Brak kalibracji lub zakresu blokuje start. Podłącz i sprawdź przycisk STOP i obie krańcówki NC. Pierwsze próby z mechaniką wykonuj poziomo, bez aparatu, z małym zakresem. B nie ma automatycznego bazowania ani ręcznego dojazdu: po odłączeniu zasilania ustaw wózek w umówionym początku zakresu, poza aktywną krańcówką; po ponownym włączeniu potwierdź ZERO. **Przycisk ZERO tylko przypisuje współrzędną, nie przesuwa wózka.**

Seria działa w jednym kierunku: stabilizacja → IR → ekspozycja i zapis → ruch → kolejna stabilizacja. Dla `N` wyzwoleń jest `N−1` przesunięć; po ostatnim pozostaje jeszcze zadany czas na ekspozycję/zapis, bez dodatkowego ruchu. Kolejne pozycje liczone są od początku serii: `start + round(i × odstęp × półkroki/mm)`, bez kumulowania błędu zaokrągleń.

Panel pokazuje żądany przesuw i pozycję końcową. Arduino niezależnie od przeglądarki sprawdza parametry oraz zakres, również po zaokrągleniu do półkroków. Dla serii wielozdjęciowej odstęp musi odpowiadać co najmniej jednemu półkrokowi. Limity przykładu: 1–500 zdjęć, odstęp 0,001–20 mm, stabilizacja 0–60 s, ekspozycja z zapisem 0,1–120 s, 1–5 ramek IR; cały skonfigurowany zakres nie może przekraczać 2 000 000 półkroków.

**Zachowanie po zakończeniu/przerwaniu:**

| Zdarzenie | Wariant B |
|---|---|
| Koniec serii | Cewki pozostają włączone, utrzymując pozycję. Kolejna seria rozpoczyna się w aktualnej pozycji, jeśli mieści się w pozostałym zakresie. Kontroluj nagrzewanie silnika. |
| Utrata Wi-Fi / zamknięcie strony | Seria trwa lokalnie. Po połączeniu panel odczytuje stan z Arduino. |
| Odświeżenie strony | Nie uruchamia serii. Polecenia sterujące używają POST, odczyt stanu używa GET. |
| STOP WWW / przycisk D2 / krańcówka | Przerwanie serii i wyłączenie cewek, bez automatycznego wznowienia. Zero staje się nieważne; sprawdź mechanikę i ponownie ustaw punkt odniesienia. |
| Restart / zanik zasilania | Brak ruchu po uruchomieniu, utrata zera i stanu serii. Nic nie jest zapisywane do EEPROM. |

## Ograniczenia prototypu

Pozycja i licznik wyzwoleń są **zadane**, nie zmierzone. Nie ma enkodera ani potwierdzenia z aparatu. Zgubione kroki, luz, ręczne przestawienie i poślizg unieważniają kalibrację/pozycję. Nie ma rampy prędkości; odstęp między półkrokami wynosi co najmniej 3 ms, a obsługa sieci może go wydłużać.

Czekanie na stabilizację i zapis nie używa wielosekundowych `delay()`. Pojedyncza ramka IR blokuje kod przez około 35 ms, a wywołania WiFiS3 również mogą opóźniać pętlę. Serwer ogranicza rozmiar i czas żądań, ale **STOP WWW ani wejście D2 nie są certyfikowanym zatrzymaniem awaryjnym**. Przy rzeczywistym obciążeniu potrzebny jest niezależny sposób odcięcia zasilania napędu oraz zabezpieczenie przed zsunięciem; wyłączenie cewek usuwa moment trzymający. Przykłady nie są przeznaczone do niezabezpieczonej pracy pionowej.

Nie wysyłaj kolejnego START, jeśli odpowiedź zaginęła — najpierw sprawdź stan. Dla przewidywalnego sterowania korzystaj z jednej karty na jednym telefonie.
