# Polecenia Arduino CLI — UNO R4 WiFi

Uruchamiaj z katalogu projektu. Wszystkie szkice wgrywa się **osobno**; wgranie kolejnego zastępuje poprzedni.

```sh
# Jednorazowo: pobierz indeksy, pakiet płytki i bibliotekę dla testu IR.
arduino-cli core update-index
arduino-cli core install arduino:renesas_uno
arduino-cli lib update-index
arduino-cli lib install 'IRremote@4.4.1'

# Kompilacja bez podłączonej płytki.
BOARD=arduino:renesas_uno:unor4wifi
arduino-cli compile --fqbn "$BOARD" test_ir_sony
arduino-cli compile --fqbn "$BOARD" test_silnika_28byj48

# Ustal port po podłączeniu przez USB. Poniższa wartość to przykład dla Linuxa.
arduino-cli board list
PORT=/dev/ttyACM0

# Wgraj test IR i otwórz monitor. Wpisz pojedynczą cyfrę 1–5, potem Enter.
arduino-cli upload -p "$PORT" --fqbn "$BOARD" test_ir_sony
arduino-cli monitor -p "$PORT" --config baudrate=115200

# Zamknij monitor (Ctrl+C). Po zmianie okablowania wgraj test silnika.
arduino-cli upload -p "$PORT" --fqbn "$BOARD" test_silnika_28byj48
arduino-cli monitor -p "$PORT" --config baudrate=115200
# + / - = obrót wału, s = stop.
```

## Panel WWW przez Wi-Fi — warianty A i B

Najpierw ustaw własne `WIFI_PASSWORD` w wybranym szkicu. B domyślnie jest symulacją. Pełne przygotowanie i połączenia: [WIFI.md](WIFI.md). Wymagane pakiety jak wyżej; `WiFiS3` jest w pakiecie płytki, a `SliderWiFi` w lokalnym katalogu `libraries`.

```sh
BOARD=arduino:renesas_uno:unor4wifi
arduino-cli compile --fqbn "$BOARD" --libraries ./libraries wifi_A_reczne
arduino-cli compile --fqbn "$BOARD" --libraries ./libraries wifi_B_seria

# Ustal port; wgraj JEDEN wybrany wariant.
arduino-cli board list
PORT=/dev/ttyACM0
arduino-cli upload -p "$PORT" --fqbn "$BOARD" wifi_A_reczne
# Zamiast A, po osobnej kompilacji B:
# arduino-cli upload -p "$PORT" --fqbn "$BOARD" wifi_B_seria
arduino-cli monitor -p "$PORT" --config baudrate=115200
# Polacz telefon z Slider-A / Slider-B i otworz adres http:// z monitora.

# Test logiki bez Arduino: polkroki, sekwencja N/N-1, granice, STOP i parser HTTP.
TEST_BIN=$(mktemp /tmp/slider-wifi-tests.XXXXXX)
g++ -std=c++11 -Wall -Wextra -Werror tests/test_slider.cpp -o "$TEST_BIN" &&
  "$TEST_BIN"
rm -f "$TEST_BIN"

# Test logiki paneli WWW bez plytki (wymaga Node.js).
node tests/test_panels.js
```

## Modele 3D (CadQuery → STL)

```sh
# Generowanie STL do modele_konstrukcyjne/stl/ (środowisko z ../../cadquery_models).
cd modele_konstrukcyjne
PY=../../../cadquery_models/.venv/bin/python
$PY lozko_silnika_28byj48/lozko_silnika_28byj48.py   # łoże silnika
$PY lozko_silnika_28byj48/mocowanie_uln2003.py       # podstawka ULN2003
$PY mocowanie_ir_5990/mocowanie_ir_5990.py           # uchwyt IR 45°
$PY tester_arca/tester_arca.py                       # kupony pasowania Arca
$PY naped_przedni/baza_napedu.py                     # v9: krótka baza, mechanika Arca z v8, silnik wpuszczony w ścianę
$PY naped_przedni/obudowa_elektroniki.py             # v9: korpus L na Arduino z wyjściem USB-C w dnie
$PY naped_przedni/pokrywa_elektroniki.py             # v9: zdejmowana pokrywa z ULN2003 i SBC-Buck02
$PY naped_przedni/zlozenie_podglad.py                # v9: trzy bryły, kolizje (w tym wtyki i wiązka), nasuwanie korpusu w bazę, kąty IR; bez STL
$PY naped_przedni/szkice/widoki_v8.py                # przekroje złożenia → szkice/widoki_v8.png
$PY naped_przedni/szkice/widok_silnika_v9.py         # v9: przekroje mocowania silnika (wałek w sprzęgle, uszy) → szkice/widok_silnika_v9.png
$PY naped_przedni/szkice/widok_sruby_v9.py           # v9: kieszenie nakrętek, wybrania łbów, blokada M5 → szkice/widok_sruby_v9.png
$PY naped_przedni/szkice/widok_oslony_ir_v9.py       # v9: boczna obudowa płytki IR (tunel z klinem u nasady, okienko, otwory na wkrętak, śruby M2,5 i M3, wiązka D5) → szkice/widok_oslony_ir_v9.png
$PY naped_przedni/szkice/szkic_wariantow.py          # szkice wariantów układu → szkice/wariant1.png, wariant2.png
$PY naped_przedni/szkice/szkic_wariantu3.py          # wariant 3 „siodło”, opisy EN → szkice/wariant3.png
$PY naped_przedni/szkice/szkic_wariantu4.py          # wariant 4 „L”, opisy EN → szkice/wariant4.png
$PY naped_przedni/szkice/szkic_wariantu4b.py         # wariant 4b „L”, proste wtyki Dupont, opisy EN → szkice/wariant4b.png
# Kopia v7 (z uchwytem IR) w naped_przedni/archiwum_v7/.
```
