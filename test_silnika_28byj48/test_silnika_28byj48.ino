// Próba stołowa, bez obciążenia: '+' lub '-' = ok. jeden obrót, 's' = stop.
// D8, D9, D10, D11 -> IN1, IN2, IN3, IN4 sterownika ULN2003.
constexpr uint8_t INPUT_PINS[] = {8, 9, 10, 11};
// Cewki działają jak elektromagnesy. Gdy sterownik przełącza zasilanie z cewki
// 1 na 2, wirnik obraca się o jeden pełny krok. Jeśli pomiędzy nimi włączymy
// cewki 1 i 2 razem, wirnik ustawi się pośrodku. Ruch 1 -> 1+2 to PÓŁKROK;
// ruch 1+2 -> 2 to drugi półkrok. Półkrok to połowa kroku, nie połowa obrotu.
// Tabelę czytaj tak: 1, 1+2, 2, 2+3, 3, 3+4, 4, 4+1 (numery włączonych cewek).
// Po ostatniej pozycji wracamy do pierwszej; czytanie wstecz odwraca kierunek.
constexpr uint8_t PHASES[] = {0x1, 0x3, 0x2, 0x6, 0x4, 0xC, 0x8, 0x9};

// O ILE obrócić wał? Przekładnia zamienia wiele obrotów wirnika na jeden
// obrót widocznego wału. Nominalnie 4096 półkroków daje obrót wału o 360°.
// To przybliżenie dla tej przekładni, nie pomiar pozycji.
constexpr uint16_t HALF_STEPS_PER_TURN = 4096;
// JAK SZYBKO? STEP_MS to odstęp między półkrokami w milisekundach (1000 ms = 1 s).
// Przy 3 ms zadany obrót trwa ok. 4096 × 3 ms = 12,3 s. Przy 5 ms: ok. 20,5 s.
// Liczba półkroków się nie zmienia. Zbyt krótki odstęp może sprawić, że wirnik
// nie nadąży za zmianami pola magnetycznego (silnik będzie gubił kroki).
constexpr unsigned long STEP_MS = 3;

uint8_t phase = 0;
int direction = 0;  // 0 = postój, +1/-1 = przejście po tabeli faz.
uint16_t remaining = 0;  // Ile półkroków zostało do zadania, nie ile zmierzył czujnik.
unsigned long lastStepMs = 0;

void writeCoils(uint8_t mask) {
  // Każdy z czterech bitów to jeden przełącznik. Np. 0x3 (binarnie 0011)
  // włącza IN1 i IN2; ULN2003 zasila wtedy obie cewki, nie samo Arduino.
  for (uint8_t i = 0; i < 4; ++i) {
    digitalWrite(INPUT_PINS[i], (mask & (1 << i)) ? HIGH : LOW);
  }
}

void stopMotor() {
  direction = 0;
  remaining = 0;
  writeCoils(0);  // Bez grzania cewek na postoju, ale też bez momentu trzymającego.
}

void handleCommand(char key) {
  if (key == '\r' || key == '\n') return;
  if (key == 's') {
    stopMotor();
    Serial.println("STOP: cewki wylaczone.");
  } else if (key != '+' && key != '-') {
    Serial.println("Komendy: + i - (obrot), s (stop).");
  } else if (direction != 0) {
    Serial.println("Silnik w ruchu. Wyslij s lub poczekaj.");
  } else {
    direction = (key == '+') ? 1 : -1;
    remaining = HALF_STEPS_PER_TURN;
    writeCoils(PHASES[phase]);  // Ustal fazę początkową przed pierwszym półkrokiem.
    lastStepMs = millis();
    Serial.println("Start obrotu.");
  }
}

void setup() {
  Serial.begin(115200);
  for (uint8_t pin : INPUT_PINS) pinMode(pin, OUTPUT);
  stopMotor();
}

void loop() {
  if (Serial.available()) handleCommand(Serial.read());

  // millis() to zegar w ms od startu programu. Jeśli od poprzedniego półkroku
  // nie minęło STEP_MS, wracamy do początku loop(): możemy od razu odebrać 's'.
  // Zegar decyduje, KIEDY zrobić następny półkrok, a licznik remaining — KIEDY skończyć.
  const unsigned long now = millis();
  if (direction == 0 || now - lastStepMs < STEP_MS) return;
  lastStepMs = now;
  if (remaining == 0) {  // Ostatnia faza również trwa pełny interwał.
    stopMotor();
    Serial.println("Koniec obrotu testowego; sprawdz znacznik na wale.");
    return;
  }
  // Wybieramy sąsiednią pozycję w tabeli. Na jej końcach 7 -> 0 i 0 -> 7.
  phase = (phase + direction + 8) % 8;
  writeCoils(PHASES[phase]);
  --remaining;
}
