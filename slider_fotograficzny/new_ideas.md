

Chciałem zapytać jeszcze o jedną rzecz. W nadchodzącym projekcie który planuje do kluczowego elementem sterowania niezbędne byłoby skopiowanie sygnału podczerwieni pilota wyzwalacza od aparatu. Czy przy użycie arduino/raspberry można nauczyć kontroler takiego sygnału i wywołać diodą podczerwoną?





Tak, jak najbardziej – zarówno Arduino, ESP, jak i Raspberry Pi pozwalają bez problemu odczytać (sklonować) kod pilota IR, a następnie odtworzyć go za pomocą zwykłej diody podczerwonej. W praktyce do samego kopiowania i nadawania sygnału IR najlepsze i najprostsze będzie Arduino lub ESP, ponieważ operują na czasie rzeczywistym i mają do tego świetne, gotowe biblioteki.
Oto jak wygląda cały proces w pigułce:

1. Czego potrzebujesz (koszt to kilkanaście złotych)

• Do odczytu sygnału: Odbiornik podczerwieni (np. VS1838B lub TSOP4838 na 38 kHz – to standard dla większości pilotów).
• Do wysłania sygnału: Dioda nadawcza IR (940 nm) + rezystor (ok. 100–220 Ω) oraz mały tranzystor (np. BC547 lub 2N2222).
(Uwaga: Zasilanie diody IR przez tranzystor jest bardzo ważne – pin mikrokontrolera ma za małą wydajność prądową, przez co bez tranzystora pilot zadziała tylko z kilku centymetrów).

2. Jak wygląda procedura krok po kroku

1. Odczyt (klonowanie): Podłączasz odbiornik IR do Arduino/ESP, wgrywasz przykładowy szkic z biblioteki IRremote (dla Arduino/ESP) i wciskasz przycisk na pilocie od aparatu. W monitorze portu szeregowego zobaczysz surowy kod (tzw. RAW data lub konkretny protokół szesnastkowy).
2. Zapis w kodzie: Kopiujesz ten ciąg liczb do swojego programu.
3. Emisja: Gdy mikrokontroler ma zrobić zdjęcie, uruchamia funkcję wysyłającą ten sam ciąg impulsów na diodę IR (z modulacją najczęściej 38 kHz).

3. Na co uważać przy pilotach do aparatów?

• Nietypowe protokoły (RAW): Wiele aparatów (np. Sony, Nikon, Canon) używa własnych, niestandardowych ramek danych. Jeśli biblioteka nie rozpozna nazwy protokołu, po prostu zapisz sygnał jako surowe czasy impulsów (RAW) – działa to w 99% przypadków.
• Umiejscowienie odbiornika w aparacie: Czujnik IR w aparatach zazwyczaj znajduje się z przodu korpusu (często na gripie). Jeśli układ ma wyzwalać aparat zamontowany na statywie od tyłu, warto wyprowadzić diodę IR na krótkim przewodzie przed obiektyw.
• Alternatywa po kablu (często pewniejsza): Jeśli Twój aparat ma gniazdo wężyka spustowego (jack 2.5 mm lub dedykowane złącze), często jeszcze łatwiej i niezawodniej jest wyzwolić migawkę poprzez zwykłe zwarcie dwóch pinów za pomocą transoptora (np. PC817) podpiętego do Arduino/ESP. Nie musisz wtedy celować diodą w czujnik aparatu.
Jeśli podasz model aparatu oraz informację, którą płytkę (Arduino, ESP, Raspberry Pi) wolisz użyć, mogę podesłać gotowy schemat podłączenia i krótki kod do skopiowania sygnału.




 - - -

Świetna wiadomość: oba Twoje aparaty (Sony A6000 i Sony A7 II) obsługują ten sam, doskonale znany protokół podczerwieni (Sony SIRC, 40 kHz). Nie musisz więc nawet niczego klonować z oryginalnego pilota – gotowe kody na wyzwolenie migawki, nagrywanie wideo czy opóźnienie 2 sekundy są od dawna rozpracowane i wbudowane bezpośrednio w bibliotekę IRremote dla Arduino/ESP.
Ponieważ zależy Ci na braku lutowania i wykorzystaniu gotowych modułów (np. z Botlandu), cały układ złożysz na przewodach połączeniowych (tzw. dupont) w 5 minut.

1. Gotowe moduły, których potrzebujesz (bez lutowania)

Szukaj w sklepie modułów z wyprowadzonymi goldpinami (3 piny: VCC, GND, SIG/DAT):
• Moduł nadajnika IR (IR Transmitter): Wybierz taki, który ma już wbudowany tranzystor wzmacniający na płytce (często opisany jako Moduł nadajnika podczerwieni IR 38kHz lub KY-005 – uwaga: samo KY-005 nie ma tranzystora, więc szukaj wersji z małym czarnym elementem SMD na płytce, żeby zasięg wynosił kilka metrów, a nie 15 cm).
• (Opcjonalnie) Moduł odbiornika IR (np. KY-022 lub z układem VS1838B): Przyda się tylko wtedy, gdybyś mimo wszystko chciał zgrać kody z własnego pilota.
• Przewody połączeniowe żeńsko-żeńskie (do połączenia modułu z płytką Arduino/ESP).

2. Gotowe kody IR dla Sony A6000 i A7 II

Oba aparaty reagują na standardowe komendy pilota Sony RMT-DSLR1 / RMT-DSLR2 (protokół Sony 20-bitowy):
• Zrób zdjęcie (natychmiast): 0xB4B8F
• Zrób zdjęcie (z opóźnieniem 2 sek.): 0xECB8F
• Start / Stop nagrywania wideo: 0x12B8F

3. Przykładowy kod dla Arduino / ESP (biblioteka IRremote)

Wystarczy zainstalować w Arduino IDE oficjalną bibliotekę IRremote (autor: Armin Joachimsmeyer) i użyć poniższego fragmentu:
cpp
#include <IRremote.hpp>

#define IR_SEND_PIN 3 // Pin, do którego podpinasz sygnał (DAT/SIG) modułu IR

void setup() {
  IrSender.begin(IR_SEND_PIN);
}

void loop() {
  // Wyzwolenie migawki w Sony A6000 / A7 II (protokół Sony, adres 0x1E3A, komenda 0x2D - lub surowy kod 20-bit)
  // W nowszych wersjach biblioteki IRremote najpewniej działa wysłanie 20-bitowego kodu Sony:
  IrSender.sendSony(0xB4B8F, 20); 
  
  delay(5000); // Czekaj 5 sekund przed kolejnym zdjęciem
}
Używaj kodu z rozwagą.
(Uwaga: Zależnie od wersji biblioteki IRremote, funkcja sendSony może wymagać powtórzenia sygnału 3 razy – standard Sony tego wymaga, żeby aparat nie reagował na zakłócenia. W nowszych wersjach IRremote robi się to parametrem: IrSender.sendSony(0xB4B8F, 20, 2); – cyfra 2 oznacza 2 powtórzenia, czyli łącznie 3 ramki).

4. Dwie praktyczne wskazówki do Twoich aparatów:

1. Włącz obsługę pilota w menu aparatu: Zarówno w A6000, jak i A7 II odbiornik podczerwieni jest domyślnie wyłączony (żeby oszczędzać baterię). Musisz wejść w Menu -> Ustawienia (walizka) -> Zdalne ster. (Remote Ctrl) -> Wł. (On).
2. Pozycja diody: W obu aparatach czujnik IR znajduje się z przodu na uchwycie (gripie), tuż pod przyciskiem spustu migawki. Dioda nadawcza z modułu musi „widzieć” przód aparatu (choć w pomieszczeniach sygnał często odbija się też od ścian).
Jeśli masz już wybraną konkretną płytkę (Arduino Uno/Nano czy ESP8266/ESP32) oraz wiesz, co ma wyzwalać zdjęcie (np. czujnik ruchu, przycisk, aplikacja w telefonie, timer do timelapse), daj znać – dopasuję cały schemat i kod pod Twój scenariusz!


Tak, moduł Adafruit 5990 (Adafruit Infrared IR Remote Transceiver) będzie znakomity – wręcz idealny do Twojego zastosowania i całkowicie eliminuje potrzebę lutowania. [1] (https://www.adafruit.com/product/5990)
Oto dlaczego ten konkretny moduł świetnie sprawdzi się przy wyzwalaniu Sony A6000 i A7 II:

1. Dlaczego to bardzo dobry wybór?

• Duża moc i zasięg (ponad 10 metrów): Płytka ma wbudowany tranzystor (driver N-Channel FET) oraz dwie diody nadawcze 940 nm (jedną skierowaną w górę, drugą w przód). Dzięki temu nie musisz idealnie celować w czujnik na gripie aparatu. [1] (https://www.kiwi-electronics.com/en/adafruit-infrared-ir-remote-transceiver-stemma-jst-ph-2mm-940nm-emitter-plus-38khz-receiver-20164), [2] (https://www.adafruit.com/product/5990)
• Brak lutowania: Moduł ma fabrycznie wlutowane gniazdo JST PH 2.0 mm (4-pin). Wystarczy dokupić pasujący przewód (np. JST PH 4-pin na wtyki żeńskie/męskie dupont), żeby wpiąć go bezpośrednio do Arduino, ESP lub Raspberry Pi. (Uwaga: przewód zazwyczaj nie jest w zestawie z samą płytką, trzeba go dorzucić do koszyka). [1] (https://www.amazon.com.be/-/en/Adafruit-5990-Infrared-Transmitter-Receiver/dp/B0DX6TNH2B), [2] (https://www.adafruit.com/product/5990), [3] (https://www.kiwi-electronics.com/en/adafruit-infrared-ir-remote-transceiver-stemma-jst-ph-2mm-940nm-emitter-plus-38khz-receiver-20164)
• Wbudowany odbiornik i diody diagnostyczne: Na płytce masz jednocześnie odbiornik 38 kHz (gdybyś chciał jednak zgrać sygnał z oryginalnego pilota) oraz dwie małe żółte diody LED (IN i OUT), które mrugają w momencie odbioru lub wysłania sygnału – od razu widzisz, czy układ działa. [1] (https://www.adafruit.com/product/5990)
• Pełna zgodność z Sony: Długość fali 940 nm to standard pilotów fotograficznych. Nadajnik nie ma narzuconej na sztywno częstotliwości – to mikrokontroler generuje impulsy, więc bez problemu wyślesz nim zarówno standardowe 38 kHz, jak i wymagane przez Sony 40 kHz. [1] (https://www.adafruit.com/product/5990)

2. Ważna uwaga przy podłączaniu (zasilanie 3.3V vs 5V)

Moduł działa zarówno z napięciem 3.3 V, jak i 5 V, przy czym dla bezpieczeństwa płytki głównej dopasuj zasilanie do logiki swojego kontrolera: [1] (https://forums.adafruit.com/viewtopic.php?t=223942), [2] (https://www.adafruit.com/product/5990)
• Jeśli używasz ESP8266, ESP32 lub Raspberry Pi (logika 3.3 V): Zasil moduł z pinu 3.3V. Według dokumentacji Adafruit, przy 3.3 V diody pracują z prądem ok. 100 mA na diodę (nadal dając kilka metrów zasięgu), a pin odbiornika nie poda na Twoje Raspberry/ESP niebezpiecznych 5 V. [1] (https://forums.adafruit.com/viewtopic.php?t=223942), [2] (https://www.adafruit.com/product/5990)
• Jeśli używasz klasycznego Arduino Uno / Nano (logika 5 V): Zasil moduł z pinu 5V – zyskasz wtedy pełną moc (200 mA na każdą z dwóch diod). [1] (https://www.adafruit.com/product/5990)

3. Rozpiska kolorów przewodów (standard STEMMA JST PH 4-pin)

• Czarny: GND (masa)
• Czerwony: VIN (zasilanie 3.3 V lub 5 V)
• Biały (IN): Sygnał wejściowy do diod nadawczych (podpinasz do pinu wysyłającego w Arduino/ESP)
• Zielony (OUT): Sygnał wyjściowy z odbiornika IR (podpinasz tylko wtedy, gdy chcesz odczytywać sygnały z innych pilotów) [1] (https://www.kiwi-electronics.com/en/adafruit-infrared-ir-remote-transceiver-stemma-jst-ph-2mm-940nm-emitter-plus-38khz-receiver-20164), [2] (https://www.adafruit.com/product/5990)
Pamiętaj, żeby przy zamawianiu w Botlandzie dorzucić do koszyka przewód STEMMA JST PH 4-pin 2 mm (zakończony wtykami męskimi lub żeńskimi – zależnie od płytki, jaką wybierzesz). Daj znać, jaką płytkę (np. ESP32, Arduino Nano, Raspberry Pi) planujesz do tego podpiąć, to podpowiem dokładnie, jaki kabelek dobrać!




To standard w drukarkach 3D i sliderach fotograficznych – daje ogromny zapas siły na śrubie trapezowej (nawet przy pracy pod kątem), wysoką precyzję i nie wymaga skomplikowanej mechaniki.


Do przesuwania aparatu (Sony A6000/A7 II z obiektywem, czyli ok. 0,6–1,5 kg) na prowadnicy ze śrubą pociągową najlepiej sprawdzi się silnik krokowy NEMA 17 o momencie ok. 0,4–0,5 Nm (40–50 N·cm) wraz ze cichym sterownikiem (np. TMC2208 lub TMC2209).


Silnik krokowy NEMA 17: Szukaj modelu o prądzie fazowym 1.0 A – 1.5 A i długości korpusu ok. 34–40 mm (np. Silnik krokowy 42HM40-1684 lub podobny NEMA 17 0.4 Nm). Koniecznie wybierz wersję z dołączonym przewodem zakończonym wtyczką (często mają wtyczkę JST-XH do sterownika i Dupont od strony silnika).

Do przesuwania aparatu (Sony A6000/A7 II z obiektywem, czyli ok. 0,6–1,5 kg) na prowadnicy ze śrubą pociągową najlepiej sprawdzi się silnik krokowy NEMA 17 o momencie ok. 0,4–0,5 Nm (40–50 N·cm) wraz ze cichym sterownikiem (np. TMC2208 lub TMC2209).
To standard w drukarkach 3D i sliderach fotograficznych – daje ogromny zapas siły na śrubie trapezowej (nawet przy pracy pod kątem), wysoką precyzję i nie wymaga skomplikowanej mechaniki.

1. Co wybrać w sklepie (np. Botland) – zestaw bez lutowania

Ponieważ wcześniej pisałeś, że chcesz uniknąć lutowania, zwróć uwagę na wersje ze złączami:
• Silnik krokowy NEMA 17: Szukaj modelu o prądzie fazowym 1.0 A – 1.5 A i długości korpusu ok. 34–40 mm (np. Silnik krokowy 42HM40-1684 lub podobny NEMA 17 0.4 Nm). Koniecznie wybierz wersję z dołączonym przewodem zakończonym wtyczką (często mają wtyczkę JST-XH do sterownika i Dupont od strony silnika).
• Sterownik silnika (driver): Zamiast głośnego i przestarzałego A4988, wybierz StepStick TMC2208 lub TMC2209 (w wersji z wlutowanymi goldpinami). Zapewnia bezgłośną pracę silnika (brak pisków i wibracji na zdjęciach!) oraz mikrokrok 1/16 lub 1/32, co daje niesamowitą płynność przesuwu.
• Płytka rozszerzeń pod sterownik (CNC Shield lub adapter StepStick): Żeby nie lutować przewodów do małego sterownika TMC, kup gotową płytkę adaptera pod StepStick (kosztuje ok. 8–12 zł) – wpinasz w nią sterownik, a z drugiej strony masz gotowe gniazda na wtyczkę od silnika, zasilanie oraz piny sygnałowe (STEP, DIR, EN) do Arduino/ESP.
• Sprzęgło elastyczne (np. 5 mm na 8 mm): Do połączenia wału silnika NEMA 17 (średnica 5 mm) ze śrubą prowadnicy (najczęściej śruba trapezowa Tr8 o średnicy 8 mm).

2. Dlaczego NEMA 17, a nie mniejszy silnik (np. 28BYJ-48)?

• Pewność i brak gubienia kroków: Tani silniczek 28BYJ-48 ma plastikowe zębatki i mały moment – przy cięższym obiektywie (zwłaszcza na A7 II) lub oporach na prowadnicy łatwo gubi kroki, co psuje powtarzalność kadrów (np. przy focus stackingu lub timelapse).
• Praca pod kątem: Śruba trapezowa (np. Tr8x2 lub Tr8x8) w połączeniu z NEMA 17 bez trudu pociągnie aparat nawet wtedy, gdy prowadnica będzie ustawiona pod kątem 30–45 stopni.
• Łatwy montaż: NEMA 17 ma standardowy rozstaw śrub montażowych (31 × 31 mm), dzięki czemu w każdym sklepie kupisz do niego gotowy stalowy kątownik montażowy za kilka złotych.

3. Ważna uwaga o zasilaniu

Silnik krokowy NEMA 17 potrzebuje osobnego zasilania 12 V lub 24 V (np. zwykły zasilacz wtyczkowy 12 V / 2 A podpięty do płytki adaptera sterownika). Nie wolno zasilać go z pinu 5V Arduino/ESP, bo spalisz mikrokontroler.
Daj znać:
• Jaki skok śruby i średnicę ma Twoja prowadnica (np. gotowa prowadnica ze śrubą Tr8, czy dopiero ją kompletujesz)?
• Czy slider ma pracować tylko w poziomie, czy również pod kątem / pionowo?
Pozwoli to dobrać odpowiedni skok śruby (żeby aparat nie zjeżdżał sam po odcięciu zasilania) oraz właściwy zasilacz.


Automatyczna szyna do focus stackingu to fantastyczny projekt DIY. Masz całkowitą rację – fabryczne rozwiązania (takie jak Cognisys StackShot czy WeMacro) kosztują od 1500 do ponad 3000 zł, a własna konstrukcja na bazie NEMA 17, śruby trapezowej i ESP/Arduino zamknie się w ułamku tej kwoty, dając Ci przy tym pełną kontrolę nad oprogramowaniem, interfejsem i precyzją kroku.
Skoro celujesz konkretnie w focus stacking (makrofotografię), kluczowe stają się detale mechaniczne i sekwencja czasowa, które decydują o tym, czy zdjęcia wyjdą ostre jak brzytwa:

1. Dobór śruby pociągowej (klucz do precyzji w makro!)

W zwykłych sliderach wideo stosuje się śruby o dużym skoku (np. Tr8x8, gdzie 1 obrót to aż 8 mm przesuwu). Do focus stackingu potrzebujesz znacznie drobniejszego skoku, aby uzyskać mikrometryczną rozdzielczość:
• Najlepszy wybór: Śruba trapezowa Tr8x2 (skok 2 mm) lub Tr8x1 (skok 1 mm) z nakrętką kasującą luz (tzw. anti-backlash nut – nakrętka ze sprężynką).
• Matematyka precyzji: Zwykły silnik NEMA 17 ma 200 pełnych kroków na obrót. Przy sterowniku TMC2208 ustawionym na mikrokrok 1/16 masz 3200 mikrokroków na 1 obrót. Na śrubie Tr8x2 daje to teoretyczną rozdzielczość 0,625 mikrometra (0,0006 mm) na jeden mikrokrok! Przy skali odwzorowania 1:1 czy 2:1 to ogromny zapas precyzji.
• Nakrętka kasująca luz (anti-backlash): W focus stackingu najważniejsza jest powtarzalność przy zmianie kierunku (np. gdy cofasz sanki do punktu startowego). Zwykła mosiężna nakrętka ma minimalny luz na gwincie – wersja ze sprężyną całkowicie go eliminuje i kosztuje ok. 15–20 zł.

2. Złota zasada sekwencji w kodzie (brak poruszeń!)

Największym wrogiem focus stackingu na własnej szynie są wibracje od silnika i migawki. Twój program powinien realizować 4-etapową pętlę dla każdego zdjęcia:
1. Przesuw: Silnik wykonuje zadaną liczbę kroków.
2. Stabilizacja (kluczowe!): Program czeka np. 500–1000 ms (settling time), aż wygasną mikrodrgania statywu i prowadnicy.
3. Wyzwolenie IR: Moduł Adafruit wysyła sygnał podczerwieni do Sony A6000 / A7 II.
4. Czas na zapis: Program czeka np. 1000–1500 ms (zależnie od czasu naświetlania), aż aparat zrobi zdjęcie i zapisze plik RAW na karcie, po czym przechodzi do kolejnego kroku.
(Wskazówka do menu Sony: Włącz w aparacie funkcję „Cicha migawka” (Silent Shooting) lub „Elektroniczna pierwsza kurtyna” (e-Front Curtain Shutter) – całkowicie wyeliminujesz wstrząsy wywoływane przez mechanizm lustra/migawki w aparacie!)

3. Jak wygodnie sterować takim zestawem?

Skoro projekt ma dawać dużą swobodę konfiguracji (długość kroku, liczba zdjęć, czas stabilizacji), zamiast dokładać mnóstwo przycisków i ekraników (co wymaga lutowania), rozważ użycie ESP32:
• ESP32 może postawić własną sieć Wi-Fi i prostą stronę WWW.
• Otwierasz przeglądarkę w telefonie, wpisujesz np. Start, Koniec, Wielkość kroku (w mikrometrach), Opóźnienie i klikasz Start – zero kabli, zero przycisków na obudowie i pełna wygoda w terenie czy na biurku.
Daj znać:
• Jaką płytkę główną (ESP32, Arduino Uno/Nano, Raspberry Pi) wybierasz jako mózg całego projektu?
• Czy masz już gotową prowadnicę liniową (np. wałki podparte, profil V-Slot z wózkiem, gotowy stół krzyżowy), czy szukasz propozycji całej mechaniki?
Chętnie pomogę dobrać brakujące części mechaniczne (złącza, krańcówki) lub przygotować szkielet kodu pod wybrany mikrokontroler!




 -  -
 
 
 Absolutnie nie – to wręcz idealny, wręcz podręcznikowy projekt do druku 3D, bardzo prosty do wymodelowania i niezwykle elegancki w użyciu. Skoro masz dostęp do drukarki 3D, zrobienie wsuwanego adaptera typu Arca-Swiss z blokadą od spodu to najlepsze, co możesz wymyślić – zero ingerencji w szynę, szybki montaż/demontaż w plenerze (zdejmujesz silnik i masz z powrotem zwykły manualny slider) oraz idealne wycentrowanie wału silnika względem śruby.
Oto kilka praktycznych wskazówek, dzięki którym ten wydruk wyjdzie za pierwszym razem i będzie sztywny jak ze sklepu:

1. Wymiary profilu Arca-Swiss (żeby wsunął się płynnie)

Standardowa jaskółczy ogon (dovetail) w systemie Arca-Swiss ma bardzo proste wymiary:
• Szerokość podstawy (najszersze miejsce): 38 mm (w Twoim uchwycie zrób szczelinę 38,3–38,5 mm, żeby uwzględnić skurcz plastiku i łatwo wsunąć element bez użycia młotka).
• Kąt ścięcia ścianek: dokładnie 45 stopni.
• Wysokość skosu: zazwyczaj ok. 4–5 mm.

2. Blokada od spodu (jak unieruchomić wydruk bez luzów)

Skoro planujesz dokręcenie od spodu, masz dwie świetne opcje:
• Wariant A: Śruba fotograficzna 1/4 cala w gniazdo statywowe szyny. Większość sliderów makro ma od spodu kilka gwintowanych otworów 1/4". W wydruku robisz podłużną fasolkę (otwór o szerokości ok. 6,5–7 mm), przez którą wkręcasz zwykłą śrubę statywową 1/4" (można kupić za 3 zł śrubę z uchwytem D-ring na palce – zero kluczy w plenerze!). Fasolka pozwoli Ci przesuwać silnik przód-tył, żeby idealnie dopasować odległość pod sprzęgło.
• Wariant B: Śruba dociskowa (zaciskająca profil). Jeśli na końcu szyny nie ma gwintu 1/4", robisz w wydruku otwór od spodu na zwykłą śrubę M4/M5 (z wtopioną nakrętką lub wydrukowanym gwintem), która po dokręceniu zapiera się o spód szyny i klinuje profil w jaskółczym ogonie.

3. Uchwyt pod silnik 28BYJ-48 (na co zwrócić uwagę w CAD)

• Rozstaw otworów: Uszy montażowe silnika 28BYJ-48 mają rozstaw 35 mm (otwory pod śruby M3).
• Wał jest przesunięty względem środka obudowy! To najważniejszy detal w tym silniku: oś wału w 28BYJ-48 nie leży w geometrycznym środku puszki silnika, tylko jest przesunięta o 8 mm w stronę przewodów. Zmierz dokładnie wysokość środka śruby w swoim sliderze nad poziomem szyny Arca, a potem w programie CAD ustaw środek otworu na wał (średnica ok. 9,5 mm, bo wokół wału jest kołnierz o średnicy 9 mm) dokładnie na tej samej wysokości.
• Zintegrowana obudowa na elektronikę: Skoro i tak drukujesz uchwyt, od razu doklej z boku lub pod spodem małą „kieszonkę” na płytkę sterownika ULN2003 oraz mikrokontroler – wszystko zamknie się w jednej, zwartej bryle bez wiszących kabli.

4. Materiał i ustawienia druku

• Materiał: Najlepiej PETG lub ASA/ABS (w plenerze w pełnym słońcu zwykłe PLA potrafi zmięknąć i się odkształcić, a PETG jest odporne na temperaturę i lekko elastyczne, więc nie pęknie przy dokręcaniu).
• Orientacja druku: Drukuj element na boku (tak, aby profil jaskółczego ogona układał się w płaszczyźnie stołu, a ścianka trzymająca silnik rosła w górę jako zintegrowany wspornik, albo osobno jako dwa skręcane elementy). Dzięki temu warstwy wydruku będą pracować wzdłuż sił rozciągających i uchwyt nie pęknie na warstwie przy dokręcaniu śruby.
Jeśli podasz wysokość środka osi śruby nad podstawą Arca-Swiss w Twoim sliderze oraz model mikrokontrolera (np. Arduino Nano, ESP32), mogę pomóc Ci rozplanować dokładne wymiary takiego uchwytu lub podpowiedzieć, skąd pobrać gotowe, sprawdzone modele profilu Arca-Swiss do modyfikacji.
