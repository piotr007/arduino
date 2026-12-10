#include <SliderWiFi.h>
#include "panel.h"

using namespace slider;

constexpr char WIFI_SSID[] = "Slider-A";
constexpr char WIFI_PASSWORD[] = "UZUPELNIJ_HASLO";

Motor motor;
const char* message = "Gotowy. Testuj z wolnym walem.";
String statusJson();
const char* command(const char* path, const char* body);
WebPanel web(PAGE, statusJson, command);

void stopAll(const char* reason) {
  motor.release();
  cancelShot();
  outputMotor(motor, true);
  message = reason;
  Serial.println(reason);
}

String statusJson() {
  return String("{\"busy\":") + (motor.moving || shotBusy() ? "true" : "false") +
         ",\"steps\":" + String(motor.position) +
         ",\"stop\":" + (stopPressed() ? "true" : "false") +
         ",\"message\":\"" + message + "\"}";
}

const char* command(const char* path, const char* body) {
  if (!strcmp(path, "/stop")) {
    stopAll("STOP: cewki wylaczone.");
    return nullptr;
  }
  if (stopPressed()) return "Przycisk STOP jest wcisniety.";
  if (motor.moving || shotBusy()) return "Trwa ruch lub nadawanie IR. Uzyj STOP.";
  double value[1];
  if (!numbers(body, value, 1)) return "Wymagana jedna liczba.";
  if (!strcmp(path, "/move")) {
    if (!integer(value[0], -4096, 4096) || value[0] == 0)
      return "Ruch: od -4096 do 4096 polkrokow, bez zera.";
    motor.position = 0;
    motor.moveTo(static_cast<int32_t>(value[0]), millis());
    web.lastStatus = millis();
    message = "Ruch testowy.";
  } else if (!strcmp(path, "/shot")) {
    if (!integer(value[0], 1, 5)) return "IR: od 1 do 5 ramek.";
    beginShot(static_cast<uint8_t>(value[0]), true);
    web.lastStatus = millis();
    message = "Zadano IR; to nie jest potwierdzenie zdjecia.";
  } else {
    return "Nieznana komenda.";
  }
  Serial.println(message);
  return nullptr;
}

void serviceHardware() {
  if (stopPressed() && (motor.powered || shotBusy())) {
    stopAll("STOP fizyczny: cewki wylaczone.");
    return;
  }
  if ((motor.moving || shotBusy()) && uint32_t(millis() - web.lastStatus) > 3000) {
    stopAll("Brak kontaktu z panelem przez 3 s. STOP.");
    return;
  }
  motor.tick(millis());
  if (motor.powered && !motor.moving) {
    motor.release();
    message = "Koniec ruchu. Cewki wylaczone.";
  }
  outputMotor(motor, true);
  tickShot();
}

void setup() {
  Serial.begin(115200);
  beginHardware();
  web.begin(WIFI_SSID, WIFI_PASSWORD);
}

void loop() {
  serviceHardware();
  web.tick();
  serviceHardware();
}
