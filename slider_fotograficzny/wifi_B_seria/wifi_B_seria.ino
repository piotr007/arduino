#include <SliderWiFi.h>
#include "panel.h"

using namespace slider;

constexpr char WIFI_SSID[] = "Slider-B";
constexpr char WIFI_PASSWORD[] = "UZUPELNIJ_HASLO";
constexpr bool DRY_RUN = true;
constexpr double MEASURED_STEPS_PER_MM = 0.0;  // Fill after measuring the mechanism.
constexpr double SAFE_TRAVEL_MM = 0.0;        // From the manually established zero.
constexpr int MOTOR_DIRECTION = 1;           // +1 or -1, verified using variant A.

constexpr double STEPS_PER_MM = DRY_RUN ? 1000.0 : MEASURED_STEPS_PER_MM;
constexpr double TRAVEL_MM = DRY_RUN ? 10.0 : SAFE_TRAVEL_MM;
Motor motor;
Series series;
bool referenced = false;
const char* message = "Ustaw punkt zero przed START.";
String statusJson();
const char* command(const char* path, const char* body);
WebPanel web(PAGE, statusJson, command);

bool configurationOK() {
  return calibrated(STEPS_PER_MM, TRAVEL_MM) &&
         (MOTOR_DIRECTION == 1 || MOTOR_DIRECTION == -1);
}

void stopAll(const char* reason) {
  series.stop();
  motor.release();
  cancelShot();
  referenced = false;
  outputMotor(motor, !DRY_RUN, MOTOR_DIRECTION);
  message = reason;
  Serial.println(reason);
}

String statusJson() {
  const bool valid = configurationOK();
  return String("{\"dryRun\":") + (DRY_RUN ? "true" : "false") +
         ",\"configured\":" + (valid ? "true" : "false") +
         ",\"referenced\":" + (referenced ? "true" : "false") +
         ",\"busy\":" + (series.busy() ? "true" : "false") +
         ",\"blocked\":" + (stopPressed() || (!DRY_RUN && limitOpen()) ? "true" : "false") +
         ",\"position\":" + String(valid ? motor.position / STEPS_PER_MM : 0, 4) +
         ",\"travel\":" + String(TRAVEL_MM, 4) +
         ",\"stepsPerMm\":" + String(STEPS_PER_MM, 4) +
         ",\"sent\":" + String(series.sent) +
         ",\"total\":" + String(series.settings.shots) +
         ",\"state\":\"" + series.name() + "\",\"message\":\"" + message + "\"}";
}

const char* command(const char* path, const char* body) {
  if (!strcmp(path, "/stop")) {
    stopAll("STOP: cewki wylaczone. Ponownie ustaw zero.");
    return nullptr;
  }
  if (!configurationOK()) return "Brak poprawnej kalibracji lub zakresu w szkicu.";
  if (stopPressed()) return "Przycisk STOP jest wcisniety.";
  if (!DRY_RUN && limitOpen()) return "Krancowka aktywna lub przerwany przewod NC.";
  if (series.busy()) return "Seria juz trwa. Uzyj STOP.";
  if (!strcmp(path, "/zero")) {
    motor.position = 0;
    referenced = true;
    series.state = Series::Idle;
    message = "Zero ustawione recznie; nie jest to pomiar czujnikiem.";
    Serial.println(message);
    return nullptr;
  }
  if (strcmp(path, "/start")) return "Nieznana komenda.";
  if (!referenced) return "Najpierw ustaw punkt zero.";
  double v[5];
  if (!numbers(body, v, 5) || !integer(v[0], 1, 500) ||
      !integer(v[2], 0, 60000) || !integer(v[3], 100, 120000) ||
      !integer(v[4], 1, 5))
    return "Parametry: N 1-500; stabilizacja 0-60000 ms; zapis 100-120000 ms; IR 1-5.";
  const Settings next = {static_cast<uint16_t>(v[0]), v[1],
                        static_cast<uint32_t>(v[2]), static_cast<uint32_t>(v[3]),
                        static_cast<uint8_t>(v[4])};
  if (!series.start(next, STEPS_PER_MM, TRAVEL_MM, motor, millis()))
    return "Seria poza zakresem lub odstep poza 0.001-20 mm / ponizej 1 polkroku.";
  motor.powered = true;
  message = "Seria dziala lokalnie, takze po odlaczeniu telefonu.";
  Serial.println(message);
  return nullptr;
}

void serviceHardware() {
  if ((referenced || series.busy() || motor.powered) &&
      (stopPressed() || (!DRY_RUN && limitOpen()))) {
    stopAll("STOP fizyczny lub krancowka. Sprawdz mechanike i ustaw zero.");
    return;
  }
  motor.tick(millis());
  outputMotor(motor, !DRY_RUN, MOTOR_DIRECTION);
  tickShot();
  if (series.tick(millis(), motor, shotBusy()))
    beginShot(series.settings.irFrames, !DRY_RUN);
}

void setup() {
  Serial.begin(115200);
  beginHardware();
  Serial.println(DRY_RUN ? "SYMULACJA: bez ruchu i bez IR." : "TRYB RZECZYWISTY: wymagane krancowki NC.");
  if (!configurationOK()) {
    message = "BLAD: uzupelnij kalibracje i bezpieczny zakres w szkicu.";
    Serial.println(message);
  }
  web.begin(WIFI_SSID, WIFI_PASSWORD);
}

void loop() {
  serviceHardware();
  web.tick();
  serviceHardware();
}
