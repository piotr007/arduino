#define IR_SEND_PIN 3
#define DISABLE_CODE_FOR_RECEIVER
#include <IRremote.hpp>
#include "SliderWiFi.h"

namespace slider {

static const uint8_t MOTOR_PINS[] = {8, 9, 10, 11};
static const uint8_t PHASES[] = {1, 3, 2, 6, 4, 12, 8, 9};
static uint8_t remainingFrames = 0;
static bool irEnabled = false;
static uint32_t frameStarted = 0;

static const char CLIENT_SCRIPT[] = R"JS(
async function request(path, body) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 2500);
  try {
    const options = {cache:'no-store', signal:controller.signal};
    if (body !== undefined) Object.assign(options, {
      method:'POST', headers:{'Content-Type':'text/plain','X-Slider-Control':'1'}, body
    });
    const response = await fetch(path, options);
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Blad HTTP ' + response.status);
    return data;
  } finally { clearTimeout(timer); }
}
)JS";

void beginHardware() {
  for (uint8_t pin : MOTOR_PINS) {
    pinMode(pin, OUTPUT);
    digitalWrite(pin, LOW);
  }
  pinMode(STOP_PIN, INPUT_PULLUP);
  pinMode(LIMIT_START_PIN, INPUT_PULLUP);
  pinMode(LIMIT_END_PIN, INPUT_PULLUP);
  IrSender.begin();
}

bool stopPressed() { return digitalRead(STOP_PIN) == LOW; }
bool limitOpen() {
  return digitalRead(LIMIT_START_PIN) == HIGH || digitalRead(LIMIT_END_PIN) == HIGH;
}

void outputMotor(const Motor& motor, bool enabled, int direction) {
  static uint8_t previous = 255;
  const uint8_t phase = direction == 1 ? motor.phase : (8 - motor.phase) % 8;
  const uint8_t mask = enabled && motor.powered ? PHASES[phase] : 0;
  if (mask == previous) return;
  previous = mask;
  for (uint8_t i = 0; i < 4; ++i)
    digitalWrite(MOTOR_PINS[i], mask & (1 << i) ? HIGH : LOW);
}

void beginShot(uint8_t frames, bool enabled) {
  remainingFrames = frames;
  irEnabled = enabled;
  frameStarted = millis() - 45;
}

void tickShot() {
  if (!remainingFrames || uint32_t(millis() - frameStarted) < 45) return;
  frameStarted = millis();
  // One frame blocks for about 35 ms; waits between frames stay interruptible.
  if (irEnabled) IrSender.sendSony(0x1E3A, 0x2D, 0, 20);
  --remainingFrames;
}

bool shotBusy() { return remainingFrames != 0; }
void cancelShot() { remainingFrames = 0; }

bool WebPanel::begin(const char* ssid, const char* password) {
  const size_t length = strlen(password);
  if (length < 8 || length > 63 || !strcmp(password, "UZUPELNIJ_HASLO")) {
    Serial.println("BLAD: ustaw w szkicu wlasne haslo Wi-Fi (8-63 znakow ASCII).");
    return false;
  }
  for (size_t i = 0; i < length; ++i) {
    if (password[i] < 32 || password[i] > 126) {
      Serial.println("BLAD: haslo Wi-Fi musi zawierac tylko drukowalne znaki ASCII.");
      return false;
    }
  }
  if (WiFi.status() == WL_NO_MODULE) {
    Serial.println("BLAD: brak modulu Wi-Fi. Sprawdz plytke i firmware ESP32-S3.");
    return false;
  }
  if (WiFi.beginAP(ssid, password) != WL_AP_LISTENING) {
    Serial.println("BLAD: nie udalo sie utworzyc sieci Wi-Fi.");
    return false;
  }
  server.begin();
  ready = true;
  Serial.print("Siec: ");
  Serial.println(ssid);
  Serial.print("Panel: http://");
  Serial.println(WiFi.localIP());
  return true;
}

void WebPanel::reply(int code, const char* type, const char* body) {
  responseBody = body;
  bodyLength = strlen(body);
  header = "HTTP/1.1 " + String(code) + (code == 200 ? " OK\r\n" : " Error\r\n");
  header += "Content-Type: ";
  header += type;
  header += "\r\nContent-Length: " + String(bodyLength);
  header += "\r\nConnection: close\r\nCache-Control: no-store\r\n";
  header += "X-Content-Type-Options: nosniff\r\n\r\n";
  offset = 0;
  started = millis();
  receiving = false;
  sending = true;
}

void WebPanel::fail(int code, const char* message) {
  Serial.print("HTTP blad: ");
  Serial.println(message);
  dynamicBody = "{\"error\":\"";
  dynamicBody += message;
  dynamicBody += "\"}";
  reply(code, "application/json", dynamicBody.c_str());
}

void WebPanel::dispatch() {
  if (!strcmp(request.method, "GET")) {
    if (!strcmp(request.path, "/")) {
      reply(200, "text/html; charset=utf-8", page);
    } else if (!strcmp(request.path, "/client.js")) {
      reply(200, "application/javascript", CLIENT_SCRIPT);
    } else if (!strcmp(request.path, "/status")) {
      lastStatus = millis();
      dynamicBody = status();
      reply(200, "application/json", dynamicBody.c_str());
    } else {
      fail(404, "Nieznana sciezka.");
    }
  } else if (!strcmp(request.method, "POST")) {
    // A foreign website cannot send this header without a CORS preflight.
    if (!request.controlHeader) { fail(403, "Brak naglowka sterowania."); return; }
    const char* error = command(request.path, request.body);
    if (error) fail(409, error);
    else reply(200, "application/json", "{\"ok\":true}");
  } else {
    fail(405, "Dozwolone GET i POST.");
  }
}

void WebPanel::close() {
  client.stop();
  receiving = sending = false;
}

void WebPanel::tick() {
  if (!ready) return;
  if (!receiving && !sending) {
    client = server.available();
    if (!client) return;
    request.reset();
    receiving = true;
    started = millis();
  }
  if (uint32_t(millis() - started) >= 1500) {
    Serial.println("HTTP: limit czasu, zamykam polaczenie.");
    close();
    return;
  }
  if (sending) {
    const size_t headerLength = header.length();
    const char* data = offset < headerLength ? header.c_str() + offset
                                             : responseBody + offset - headerLength;
    const size_t left = offset < headerLength ? headerLength - offset
                                              : bodyLength - (offset - headerLength);
    if (!left) { close(); return; }
    const size_t chunk = left > 256 ? 256 : left;
    const size_t written = client.write(reinterpret_cast<const uint8_t*>(data), chunk);
    if (!written) { Serial.println("HTTP: blad zapisu."); close(); return; }
    offset += written;
    return;
  }
  const int available = client.available();
  if (available <= 0) {
    if (!client.connected()) close();
    return;
  }
  uint8_t buffer[64];
  const int received = client.read(buffer, available > 64 ? 64 : available);
  for (int i = 0; i < received && !request.complete && !request.error; ++i)
    request.feed(char(buffer[i]));
  if (request.error) fail(request.error, "Nieprawidlowe lub zbyt duze zadanie HTTP.");
  else if (request.complete) dispatch();
}

}  // namespace slider
