// Sony a6000: jedna cyfra w monitorze portu = jedna próba wyzwolenia.
// D3 -> IRout (zielony) modułu Adafruit 5990. IRin nie jest potrzebny.
#define IR_SEND_PIN 3
#define DISABLE_CODE_FOR_RECEIVER
#include <IRremote.hpp>  // IRremote 4.4.1

// Dawne 0xB4B8F (MSB first) po odwróceniu 20 bitów to 0xF1D2D.
// W API LSB first 7 najmłodszych bitów to komenda, pozostałe to adres.
constexpr uint16_t SONY_CAMERA = 0x1E3A;
constexpr uint8_t SHUTTER = 0x2D;

void setup() {
  Serial.begin(115200);
  IrSender.begin();
}

void loop() {
  if (!Serial.available()) return;
  const char key = Serial.read();
  if (key == '\r' || key == '\n') return;
  if (key < '1' || key > '5') {
    Serial.println("Wyslij jedna cyfre 1-5: liczba ramek w jednej probie.");
    return;
  }

  const uint8_t frames = key - '0';
  // Biblioteka sama generuje 40 kHz i odstęp Sony między początkami ramek.
  // Parametr to DODATKOWE powtórzenia: dla 3 ramek przekazujemy 2.
  IrSender.sendSony(SONY_CAMERA, SHUTTER, frames - 1, 20);
  Serial.print("Wyslano ramek: ");
  Serial.println(frames);  // Potwierdza nadanie, nie wykonanie zdjęcia.
}
