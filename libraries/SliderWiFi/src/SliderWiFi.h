#pragma once

#include <Arduino.h>
#include <WiFiS3.h>
#include "SliderLogic.h"
#include "SliderHttp.h"

namespace slider {

constexpr uint8_t STOP_PIN = 2;  // Normally open button to GND.
constexpr uint8_t LIMIT_START_PIN = 4;  // NC switches to GND, live variant B.
constexpr uint8_t LIMIT_END_PIN = 5;

void beginHardware();
bool stopPressed();
bool limitOpen();
void outputMotor(const Motor& motor, bool enabled, int direction = 1);
void beginShot(uint8_t frames, bool enabled);
void tickShot();
bool shotBusy();
void cancelShot();

class WebPanel {
 public:
  using Status = String (*)();
  using Command = const char* (*)(const char*, const char*);

  WebPanel(const char* page, Status status, Command command)
      : page(page), status(status), command(command), server(80) {}

  bool begin(const char* ssid, const char* password);
  void tick();
  uint32_t lastStatus = 0;

 private:
  const char* page;
  Status status;
  Command command;
  WiFiServer server;
  WiFiClient client;
  Request request;
  bool ready = false, receiving = false, sending = false;
  uint32_t started = 0;
  String header, dynamicBody;
  const char* responseBody = nullptr;
  size_t offset = 0, bodyLength = 0;

  void reply(int code, const char* type, const char* body);
  void fail(int code, const char* message);
  void dispatch();
  void close();
};

}  // namespace slider
