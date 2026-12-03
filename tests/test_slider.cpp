#include "../libraries/SliderWiFi/src/SliderLogic.h"
#include "../libraries/SliderWiFi/src/SliderHttp.h"
#include <assert.h>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

using namespace slider;

void testNumbers() {
  double values[5];
  assert(numbers("5 0.2 750 1500 3", values, 5));
  assert(values[0] == 5 && values[1] == 0.2 && values[4] == 3);
  for (const char* text : {"", "5 0.2", "5 0.2 750 1500 3 extra", "nan", "inf", "1e999", "2x", "2 "})
    assert(!numbers(text, values, 1));
  assert(!integer(1.5, 1, 5));
  assert(!integer(-1, 1, 5));
  assert(integer(5, 1, 5));
}

void testMotor() {
  Motor motor;
  motor.moveTo(2, 0);
  motor.tick(2);
  assert(motor.position == 0 && motor.moving);
  motor.tick(3);
  assert(motor.position == 1 && motor.phase == 1);
  motor.tick(1000);
  assert(motor.position == 2 && motor.moving);  // No burst of overdue steps.
  motor.tick(1003);
  assert(!motor.moving && motor.powered);
  motor.moveTo(0, 1003);
  motor.tick(1006);
  motor.tick(1009);
  motor.tick(1012);
  assert(motor.position == 0 && motor.phase == 0 && !motor.moving);
  motor.release();
  assert(!motor.powered);
  motor.moveTo(2, UINT32_MAX - 1);
  motor.tick(1);
  assert(motor.position == 1);  // millis() rollover.
  motor.release();
  motor.tick(100);
  assert(motor.position == 1 && !motor.moving);
}

void testBounds() {
  Settings s = {5, 0.2, 750, 1500, 3};
  assert(fits(s, 1000, 0.8, 0));
  assert(!fits(s, 1000, 0.799, 0));
  assert(!fits(s, 1000, 0.8, 1));
  assert(!fits(s, 1000, 10, -1));
  assert(!fits(s, 0, 10, 0));
  assert(!fits(s, 1000, 0, 0));
  assert(!fits(s, 1000000, 200, 0));
  assert(!fits(s, std::numeric_limits<double>::quiet_NaN(), 10, 0));
  s.spacingMm = 0.0009;
  assert(!fits(s, 1000, 10, 0));
  s.spacingMm = std::numeric_limits<double>::infinity();
  assert(!fits(s, 1000, 10, 0));
  s = {2, 0.5, 0, 100, 1};
  assert(!fits(s, 3, 0.5, 0));  // Rounded endpoint must also fit.
  s = {1, 0.2, 0, 100, 1};
  assert(fits(s, 1000, 10, 10000));
  s.shots = 501;
  assert(!fits(s, 1000, 100, 0));
}

void testSeries(unsigned count) {
  Motor motor;
  motor.position = 10;
  Series series;
  Settings s = {static_cast<uint16_t>(count), 0.15, 7, 100, 3};
  assert(series.start(s, 10, 100, motor, 0));
  assert(!series.start(s, 10, 100, motor, 0));
  std::vector<int32_t> positions;
  uint32_t irUntil = 0, lastShot = 0;
  uint32_t time = 0;
  for (; time < 10000 && series.busy(); ++time) {
    motor.tick(time);
    if (series.tick(time, motor, time < irUntil)) {
      assert(!motor.moving);
      positions.push_back(motor.position);
      irUntil = time + 120;
      lastShot = time;
    }
  }
  assert(series.state == Series::Done && series.sent == count);
  assert(positions.size() == count);
  for (unsigned i = 0; i < count; ++i)
    assert(positions[i] == 10 + lround(i * s.spacingMm * 10));
  assert(motor.position == positions.back());
  assert(time >= lastShot + 120 + s.exposureMs);
  assert(!motor.moving);
  if (count > 1) assert(motor.powered);  // Hold position after a series.
}

void testStopAndRollover() {
  for (Series::State state : {Series::Settling, Series::Sending, Series::Exposing, Series::Moving}) {
    Motor motor;
    motor.moveTo(100, 0);
    Series series;
    series.state = state;
    series.stop();
    motor.release();
    for (uint32_t t = 0; t < 1000; ++t) {
      motor.tick(t);
      assert(!series.tick(t, motor, false));
    }
    assert(!series.busy() && motor.position == 0 && !motor.powered);
  }
  Series series;
  Motor motor;
  Settings s = {1, 0.1, 5, 100, 1};
  assert(series.start(s, 1000, 10, motor, UINT32_MAX - 2));
  assert(!series.tick(1, motor, false));
  assert(series.tick(2, motor, false));
}

Request requestFrom(const std::string& text) {
  Request request;
  for (char c : text) request.feed(c);
  return request;
}

void testHttp() {
  auto get = requestFrom("GET /status HTTP/1.1\r\nHost: 192.168.4.1\r\n\r\n");
  assert(get.complete && !get.error && !strcmp(get.path, "/status"));
  auto post = requestFrom("POST /move HTTP/1.1\r\ncontent-length: 3\r\nx-slider-control: 1\r\n\r\n128");
  assert(post.complete && !post.error && post.controlHeader && !strcmp(post.body, "128"));
  auto empty = requestFrom("POST /stop HTTP/1.1\r\nContent-Length: 0\r\n\r\n");
  assert(empty.complete && !empty.error && !empty.controlHeader);
  auto partial = requestFrom("POST /move HTTP/1.1\r\nContent-Length: 3\r\n\r\n12");
  assert(!partial.complete && !partial.error);
  partial.feed('8');
  assert(partial.complete);
  partial.reset();
  for (char c : std::string("GET / HTTP/1.0\r\n\r\n")) partial.feed(c);
  assert(partial.complete && !partial.error && partial.body[0] == '\0');
  assert(requestFrom("POST /move HTTP/1.1\r\nContent-Length: 161\r\n\r\n").error == 413);
  assert(requestFrom("POST /move HTTP/1.1\r\nContent-Length: -1\r\n\r\n").error == 400);
  assert(requestFrom("POST /move HTTP/1.1\r\nContent-Length: 1\r\nContent-Length: 1\r\n\r\n1").error == 400);
  assert(requestFrom("POST /move HTTP/1.1\r\nTransfer-Encoding: chunked\r\n\r\n").error == 400);
  assert(requestFrom("GET / HTTP/1.1\r\nInvalid header\r\n\r\n").error == 400);
  assert(requestFrom("GET / HTTP/1.1 BAD\r\n\r\n").error == 400);
  assert(requestFrom("GET / HTTP/1.1\r\nLong: " + std::string(2100, 'a')).error == 431);
  auto maximum = requestFrom("POST /start HTTP/1.1\r\nContent-Length: 160\r\n\r\n" + std::string(160, '1'));
  assert(maximum.complete && !maximum.error && strlen(maximum.body) == 160);
  assert(requestFrom(std::string("GET /\0 HTTP/1.1\r\n\r\n", 20)).error == 400);
}

int main() {
  testNumbers();
  testMotor();
  testBounds();
  testSeries(1);
  testSeries(5);
  testStopAndRollover();
  testHttp();
  std::cout << "OK: motor, series, bounds, STOP, rollover, numbers, HTTP\n";
}
