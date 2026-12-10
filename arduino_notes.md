



W drodze do realizacji projektu automatyzacji slidera do socus bracketingu potrzebuje
przygotować cześciowe elementy do testów.

1. W pierwszej kolejności chciałbym przygotować testową obsługę:

Modułu z nadajnikiem i odbiornikiem podczerwieni - 940nm + 38kHz - STEMMA JST PH 2mm - Adafruit 5990 

Przygotuj proszę przykładowy kod Arduino wyzwalacza migawki aparatu sony a6000.

W pliku [new_ideas.md](slider_fotograficzny/new_ideas.md) znajdują notatki z zbierania informacji o tym jak wyzwalać migawkę w aparacie Sony a6000 za pomocą podczerwieni.

Możesz je wykorzystać bo temat wydaje sie dobrze rozpoznany.

Projek powstaje aby zweryfikować fizycznie działąnie tych założeń m.in ilości wywołań do zwolnienia migawki.

2. Drugim elementem będzie Silnik krokowy z przekładnią 28BYJ-48 5V/ 0.1A/ 0,03Nm ze sterownikiem ULN2003 

Tutaj również potrzebuję symulacji np. pełnego obrotu silnika.

Przydatne będą komentarze w kodzie wyjaśniające działanie poszczególnych fragmentów kodu.


3. Trzeci element to nowy model arduino z modułem WIFI. Zastanawiam się czy można byłoby zaprogramować prostą stronę aby móc sterować działniem takiego silnika krokowego.
Przeczytałem że na ESP jest chyba taka możliwośc aby połączyć się przez telefon a ESP i np wpisując pewne wartości uruchomić jakąś sekwencję ruchu silnika krokowego. Zastanawiam się czy arduino ma równiez atką możliwość. Arduino w tym projekcie będzie lepsze ze względówn na 5V zaislanie czujnika IR.

Przygotuj na podstawie tego zestawienia plan nowego projektu automatycznego slaidera zatępującego focus braketing wbudowany. Przykłądowe kody umieśc w noych katalogach odpowiednio dla czujnika IR i dla silnika krokowego.




W toku prac na sliderem niejako równolegle musimy przygotować konstrukcje nośne pod nasze elementy. Chciałbym żebyśmy stworzyli:
1. pionowe, testowe łoże silnika krokowego - widzę że zawier on dość dobrą dokumentację która powinna nam pozwolić na budowę. Wrzuciłem dwa pliki z dokumentacją graficzną, ale pewnie łatwiej będzie ci pozyskać wymiary z dokumentacji.
   dodatkowo będziemy potrzebować mocowania pod sterownik ULN2003 jako dodatkowy element.
2.  mocowania czujnika IR który wybraliśmy - Adafruit 5990
3. mocowania arca swiss - tutaj chodzi o wsuwany element z boku prowadnicy która w wybranym rozwiązaniu zachowyje w pełni ten standard. Chciałbym tu stworzyć taki testowy element. Chodzi nam o stworzenie testowych elementów które posłużą nam do zbudowania całęgo urządzenia.
   Stworzyliśmy kilka projetów korzystając z pythonowego cadquery. Katalog znajduje się powyżej tego projektu /cadquery_models. Myślę że to narzędzie może okazać się dobre do tego celu. Chodzi mi docelowo o stworzenie trzech takich elemetów STL.

Stwórzmy oddzielny katalog na modele konstrukcyjne.
Myślę że do każdego elementu dobrze będzie stworzyć plik readme.md lub plik planu aby spisywać i modyfikować założenia do tcy poszczególnych elementów.

 - -  


Nie mamy zweryfikowanych wymiarów, ale je możemy dopracować później. Myślę że może udać się rozmieścić wszystkie elementy z jednej strony. tylko silnik będzie wstawał a nadajnik IR będzie z boku prowadnicy więc nie będa wchodzić w kadr.
Umiejscowienie wszystkich elementów w jednym miejscu pozwili na eliminacje połączeń sygnałowych wrażliwych w terenie. Płytka adruino mogłaby być zainstalowan od spodu slidera. MOże być na płtce dokręconej do bazy która zawiera mocowanie wsuwane arca swiss i mocowanie ślinika połączonego sprzęgłem z wałem prowadnicy. Rączkę pokrętła wału w tym celu zdemontujemy. Od spodu z boku slidera będzie umieszczony nadajnik IR. Musi on być skierowany w kierunku czujnika aparatu. Nadajnik IR jest umiejscowiony z boku płytki nie na jej powierzchi z tego co widzę więc powierzchnia płyki musi być skierowana w stronę aparatu. Kontroler silnika możemy umieścić pod spodem bazy do której na dystansach przykręcimy płytke arduino. Całość powinna się zamknąć a przewody powinny być poprowadzone gdzieœ we wnętrzu konstrukcji aby zminimalizować ryzyo uszkodzenia. Wymiarowanie elementów pozostawiamy jak przyjąłeś. Skorygujemy model po dokładnych pomiarach i próbnych wydrukach.



Fajne, ale potrzebne jest wykonanie otworów z zagłębieniem pod s©uby montażowe elektroniki.

Czujnik IR jest teraz skierowany odbiornikiem IRin zlokalizowanym na środku płytki w stronę aparatu. Z tego co widzę to element nadawczy jest z boku płytki - IR out. Więc ten element musimy obrócić nadajnikiem w stronę aparatu, ale sam pomysł jest świetny.

Możesz jeszcze przygotować przykład programowania wywołania sekwencji przez stronę www? Wyobrażam sobie że będzie można określić ilość zdjęć czyli ilość kroków oraz długość kroku w obrotach wału silnika krokowego co przekłąda się 1:1 na obroty śruby prowadnicy. Mżna by to wyskalować w mm znająć odległość przesuwu per obrót wału.


Do obudowy elektronik dobrze byłoby upchnąc jeszcze modł zasilania bo nie chcemy zasilać silnika z arduino. Nalazłem LAOMAO DC-DC 12 V do 3,3 V 5 V 12 V Multi-Wyjście Breadboard Zasilacz Adapter Power Supply moduł kompatybilny z Arduino (3 sztuki) na Amazon, ale może wybierzemy coś innego. To jest w prawdzie nieduże i ma otwór mocujący co po ustabilizowaniu ogranicznikami przesuwu może wystarczyć do pewnego montażu. Może adruino pozostanie na dole a na ścinach bocznych zmieścimy regulator i stabilizator napięcia?

SBC-Buck02 (31×46×19 mm, 4 otwory w narożnikach, zacisk śrubowy) to dobry wybór. Zanim spytam o rozmieszczenie, sprawdzam długość prowadnicy, bo od niej zależy miejsce na zacisk statywu.


Tuleje otwory montażowe regulatora najechały na ścianę. Trzena to poprawić Nie możemy tej przetwornicy przykręcić do ścinay bez sanek przekręcając ją o 90 stopni względem bieżącego położenia w tej części gdzie teraz jest? Tylko obróćmy podwójnym otworem montażowym do wnętrza obudowy bo tam są przykręcane złącza. Przewody przykręcę wcześniej więc z monatażem nie będzie chyba problemu. W obecnym stanie znów trafiliśmy przewoadmi w ścianę. Przecież zmieści się nad arduino nie mam racji? Wyprowadzenia przewodów sygnałowych arduino powinny się spokojnie zmieścić. Spróbujmy proszę.


 - - -

Po pierwszym wydruku.


Po zakupie slidera okazało się, że mocowanie arca swiss jest umiejscowione w taki sposób, że 

obudowa elektroniki znajdowałaby się w obecnym rozlokowaniu elementów na górze.

Ta pozycja ta jest jednak bardzo korzystna z uwagi na przesuw slidera.

Profil slidera to jaskółcze wcięcie pod którym znajduje się 9,1mm profil.
Szerokość profilu to 38mm. Wysokość profilu wraz z wcięciem arca swiss to 14mm.
Wcięcie jaskółcze znajduje się od strony mocowania apratu na nieruchomym nosidle aparatu i przemieszcza się razem z górą slidera. Od spodu jest przykręcone porstpadłościenne mocowanie do statywu o szerokości równej sliderowi to jest 38mm.

Oznacza to, że nie koliduje to z pełnym zakresem działania slidera.

Duże pudło elektroniki jednak mogło by być w polu widzenia obiektywu.

Mocowanie jest bardzo solidne i pomyślałem, że możemy je przenieść za silnik czy po drugiej stronie mocowania arca swiss po przeciwnej stronie co teraz.

Mamy tu jednak nadajnik IR który moglibyśmy trochę zabudować lub przemieścić.

Druk wykonałem na nozzle 1.0mm więc wydruk nie jest zbyt precyzyjny. Nie da się go całkiem osadzić na całym mocowaniu. Do jakiegoś 1 cm da się przy użyci wsunąć więc nie wymaga bardzo dużej korekty.

Wał ma 4mm. Przechodzi przez łożysko które wypełnia 9mm otwór oddalony od krawędzi przeciwnej do jaskółczego ogona o 0,5mm (od brzegu profilu).

Mocowanie ślinika jest więc za wysoko - nie osiowo względem wału nawet uwzględniając mocowanie z tolerancją jaką bardzo słusznie zastosowałeś.

- -  - 


Mocowanie bazy napędu do arca swiss wyszło idealnie i możemy je utrwalić w planie aby można je było przenosić lub użyć w inny projekcie.

Co do umiejscowiena elektroniki to mam ochotę spróbowac jeszcze innego wartiantu.

Skoro aparat jest obiektywem skierowany w stonę naszej konstrukcji to jej długość staje się problemem.

Pomyślałem, aby umieścić elektronikę na powierzchni prowadnicy tam gdzie mamy mocowanie. Można je wydłużyć a wszystkie elementy postarać się umieścić jak najbardziej płasko, aby nie wchodziły w pole widzenia obiektywu.

Wysokość od powierzchni do podstawy apratu to 23mm. Jak ustaliliśmy stopa apratu jest zintegrowana z profilem więc na górze mamy całą powierzchnię do dyspozycji. Rozmieszczenie elemtów wzdłuż profilu na płasko na całej długości nie zaszkodzi polu widzenia.
Przmieszcza się stopka połączona z wałem stożkowym od spodu.

Konstrukcja taka byłaby też bardziej zwarta i wygodniejsza chyba do mocowania czujnika IR.

Możesz przeanalizować taki układ i sprawdzić czy dali byśmy radę?

Przygotuj proszę taki obrazek wariantu jak ostatnio. Tamtych poprzednich nie usuwaj.

Ilustrację przygotuj go proszę z opisami w całości w języku angielskim.

W moim pomyśle istotne jest to żeby nie pójść za daleko na wysokość a bardziej wszerz a jednocześnie aby konstrukcja była możliwie zwarta.

Co do wydruku i przymiarów to mam uwagę, że płytka pod regulator silnika znalzała się przy samym silniku i trudno byłoby ją zamocować.

Samo mocowanie silnika pod względem osiowości wału silnika względem wału slidera wydaje się badzo dobre. Sprzęgło elastyczne ma 25mm długości a ściana mocowania silnika skraca długość wału możliwą do przymocowania sprzęgła. Powinno wsytaczyc ale trzeba to uwzględnić przy wymierowaniu. Później zainstaluję sprzęgło więc będę mógł to w pełni zweryfikować.

Nie musimy usuwac poprzednich modeli STL bo są wersjonowane po dacie.

Drobna uwaga to taka, że wyprowadzenia przewodów przetwornicy napięcia są od strony podwójnego mocowania i przydałoby się więcej miejsca bo przewody są przykręcane i może to być wiązka kilku przewodów.

 - - -

Ilustracja mojego pomysłu uświadomiła mi wyjątkową nieporęcznośc tego rozwiązania. A jeśli spróbowalibyśmy umieścić elektronikę pod silnikiem ale nie jak w pierwszym wariancie poziomo, ale jakoś pionowo w kształcie litery L gdzie krótszy odcinek to elemet wsówany w arca swiss i silnik a dłuższy odcinek litery L to elementy elektroniki?

W poprzednim wariancie gdzie elektronika była na przedłużeniu za silnikiem wchodziła w pole widzenia obiektywu co dobrze widać na ilustracji wariantu 1, który wcześniej wybrałem.

Wiec wyobrażam sobie to jako wariant 1, ale z elektroniką obróconą aby jak najmniej wchodzi w pole widzenia obiektywu.

Spróbuejsz przygotować taki wariant?

Opis ilustracji poproszę w całości w języku angielskim.

  - - 

Dupont 90° nie staty odpada bo mamy już przewody proste do nadajnika IR i do silnika. Możemy poszerzyć obudowę o tyle żeby dało się użyć prostych przewodów?

 - - 


Chciałbym inaczej zamontować silnik w wybranym przeze mnie wariancie 9.

Sprzęgło ma 24,5 mm długości i 18,5mm średnicy. Wał silnika jest dość krótki i fajnie jeśli wchodziłoby całe do sprzęgła.

Obecnie ściana montażowa silnika jest bardzo gruba i spora część wału nie jest dostępna.

Uszy silnika są płąskie i stalowe więc nie uginają się. Może dałoby się wpuścić silnik w całości a pozostawić same uszy do przykręcenia? Mam na myśli też przykręcenie uszu silnika od drugiej strony ściany montażowej niż obecnie.

Zastanawiałem się nad wykonaniem pogłębienia, ale to również zmiejszyłoby osadzenia sprzęgła na wale.

Całą wystającą z obudowy część wału bowiem można wsunąć do sprzęgła i tak chciałbym zrobić.

Wał silnika przy ujściu jest obudowany wystającym oierścieniem na wysokość 1,5mm od powierzchni i o średnicy 9mm.

Jak wcisnać całkowicię wał silnika i wał prowadnicy to otrzymujemy 26 mm długości pomiędzy płasczyzną uszu silnika a płaszczyzną końca prowadnicy. Oczywiście trzeba zostawić jakiś 1mm aby sprzegło nie tarło o slider ani o obudowaę silnika.

Mam prośbę, aby wszystkie skrypty pomocnicze i inne elementy jakie generujesz tworzyć je w tym projekcie a nie w katalogu domowym .copilot.
Chodzi o to, aby projekt był bardziej przenośny bo na różnych kompurterach przeprowadzam kolejne etapy prac.


 - - -


Chciałbym zastosowac do montażu wszędzie nylonowe śruby krzyżowe z łbem soczewkowym.

Zmieńmy śrubę M4 na M5 do blokady arca swiss bo nie mam takiej o długości więcej niż 15mm. M5 mam w długości 20mm.


  - -

W obudowie elektroniki znajdują się dwa mocowania śrubowe bardzo blisko siebie. Ponieważ obudowę będę drukował na płasko aby zminimalizowa support ich odległość jest zbyt mała aby suport się zmieścił i moglibyśmy je połączyć niewlując przerwę. Wtedy przy druku w poziomie support będzie zbędny. Chodz o te mocowania od strony nadajnika IR.

- - -

Zastanawiam się jeszcze na niewielką, niepełną zabudową nadajnika IR.
Chodzi o mechaniczną osłonę ponieważ najnik jest na brzegu i łatwo będzie uderzyć w niego.

 - -

Ok, ale możemy dodąć też wzmocnienie po drugiej stronie - taki trójkątny element w samym rogu aby wypełnił narożnik. Co do tej  ściany to po przeciwenj stronie od nadajnika IR można dać mu podporę trójkątnego profilu bo w tym kształcie łatwo go będzie ułamać. Jeśłi damy solidą podporę a po drugiehj stronie w rogu obudowy jakiś trójątny element to powinno wsytarczyć. Moglibyśmy spróbować połączyć je jakoś np. dwoma żebrami albo wąskim profilem z minimalny otworem na  środku płytki nadajnika bo tam zdaje sie jest odbiornik który kiedyś może się przydać.

 - - -


Złożona konstrukcja. A nie moglibyśmy dodać z boku obudowę tego nadajnika IR. Przewód komunikacyjny wychodzi z boku płytki a nie do góry. Ewentualnie wystarczy otwór aby zystakć widocznośc odbiornika IR plus dodatkowo dwa otwory śrubokręt do montażu śrub. Można przecież wyjść ponad płytkę nadajnika IR i ten boczny otówr w obudowie i tam zrobiś łączenie srubami obudowy elektroniki z bazą napędu. Mam na myśli taki tunel z grubszymi ściankami. Nie zasłoni on przeciez nadajnika IR. Baza napędu od strony nadajnika IR ma dwa schodki. Obudowę można by zrobić od brzegu na całej jego szerokości rezygując z tej równi pochyłej. Obudowę elektroniki i bazę napędu można by skręcić dwiema śrubami.
Nie będziemy mieli tak skomplikowanego ujładu wsporników.
Zauważyłem że podpory nadanika IR i tuleje montażowe przybały ksztłat kropli - taki dziubek powstał i nie są w pełni okrągłe.





 - - -



Ok. Chciałbym wprowadzić tylko niewielką zmianę a mianowicie poszerzyć ściankę boczną tunelu nadajnika IR. Chodzi mi o ten cienki fragment łączenia ze scianą boczną obudowy elektroniki. Przed przykręceniem sam tak elemet łatwo byłoby ułamać np. przy mintażu. Przy samym łączeniu dodałbym wzmocnienie aby zwiększyć kontakt ze ściną elektroniki.



 - - 

Srubę blokującą arca swiss zwiększyliśmy do 5mm, ale zapomnieliśmy powiększyć otwór na nakrętkę gdzie cały czs mamy pod 4mm.




matplotlib




Mocowanie silnika a dokładnie arca swiss jest niejako na odwrót. Gdyby przymocować obudowę elektroniki to 





Chciałbym rozpoznać możliwość stworzenia urządzenia na arduino lub jakimś innym mikrokontrolerze gdzięki któremu mógłbym sterować statusem MS Teams.

Celem urządzenia jest sygnalizacja statusu poprzez LED
Zielony żółty i czerwony. Chciałbym aby urządzenie mogło zmieniać status w MS Teams na podstawie np. przycisku odpowiadającego kolorom LED.

Często zdarza mi się, że po powrocie z przerwy nie zmieniam statusu w MS Teams i niektórzy myślą, że jestem niedostępny.

Można ny wysyłąć może skrót klawiszowy który zmieniałby status bez synchronizacji.
Wtedy zmieniałbym status z urządzenia zakładając, że to co wybrałem odpowiada statusowi w aplikacji. Wiem, że synchronizacja z MS Teams w przeglądarce może być bardzo trudna, ale cel jest nie tyle w wygodzie co w informacji o statusie.

W zasadzie ze zmiany statusu można by całkowicie zrezygnować a skoncentrować się na samej sygnalizacji.

Jakie mamy możliwości w tym zakresie?

Stwórzmy plan takiego urządzania w oddzielnym katalogu i pliku parkdown planu.

Zapisujmy wszystkie ustalenia i pomysły w tym pliku. Wtedy będziemy mogli je modyfikować i uzupełniać.






