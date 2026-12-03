# Modele konstrukcyjne slidera (CadQuery → STL)

Elementy testowe do zbudowania slidera. Każdy element ma własny katalog i `README.md` z założeniami, listą rzeczy do sprawdzenia i historią zmian. Po pomiarach aktualizuj README, a potem parametry na górze skryptu.

| Katalog | Element | STL |
|---|---|---|
| [naped_przedni](naped_przedni/README.md) | **zespół docelowy (v8):** płyta-pokrywa na jaskółce Arca + silnik + ULN2003, obudowa przed prowadnicą z Arduino, przetwornicą i IR na prawej ścianie | `baza_napedu_*.stl`, `obudowa_elektroniki_*.stl` |
| [lozko_silnika_28byj48](lozko_silnika_28byj48/README.md) | pionowe łoże silnika + podstawka ULN2003 | `lozko_silnika_28byj48_*.stl`, `mocowanie_uln2003_*.stl` |
| [mocowanie_ir_5990](mocowanie_ir_5990/README.md) | boczny uchwyt IR pod kątem 45° | `mocowanie_ir_5990_prawa_*.stl` |
| [tester_arca](tester_arca/README.md) | 5 kuponów pasowania profilu Arca | `tester_arca_*.stl` |

Wymiary w mm. Pliki STL trafiają do `stl/` z datą i godziną w nazwie, jak w `../cadquery_models`. Używamy środowiska CadQuery 2.8.0 z `../cadquery_models/.venv`.

```sh
cd modele_konstrukcyjne
PY=../../cadquery_models/.venv/bin/python
$PY lozko_silnika_28byj48/lozko_silnika_28byj48.py
$PY lozko_silnika_28byj48/mocowanie_uln2003.py
$PY mocowanie_ir_5990/mocowanie_ir_5990.py
$PY tester_arca/tester_arca.py
$PY naped_przedni/baza_napedu.py
$PY naped_przedni/obudowa_elektroniki.py
$PY naped_przedni/zlozenie_podglad.py    # tylko kontrola kolizji i kątów IR
$PY naped_przedni/szkice/widoki_v8.py    # przekroje złożenia → PNG
```

W CQ-Editorze skrypty pokazują model przez `show_object`. Zespół `naped_przedni` ma wszystkie parametry we wspólnym `naped_model.py`.

## Wspólne założenia

- Model jest w orientacji druku: to, co leży na Z = 0, kładziesz na stole.
- Wszystkie elementy drukują się bez podpór.
- Luz pasowania z poprzednich projektów (PLA, `../cadquery_models/printer_fit_calibration.md`): 0,2 mm łącznie dla przesuwnej pokrywki. Dla profilu Arca luz dobierze tester.
- Wymiary z niepewnych źródeł są oznaczone w README jako **zmierz**.
