#pragma once

#include <stdint.h>
#include <stdlib.h>
#include <math.h>

namespace slider {

inline bool numbers(const char* text, double* values, unsigned count) {
  for (unsigned i = 0; i < count; ++i) {
    if (!*text || *text == ' ') return false;
    char* end;
    values[i] = strtod(text, &end);
    if (end == text || !isfinite(values[i])) return false;
    if (i + 1 == count) return *end == '\0';
    if (*end != ' ') return false;
    text = end + 1;
  }
  return false;
}

inline bool integer(double n, double low, double high) {
  return isfinite(n) && n >= low && n <= high && floor(n) == n;
}

class Motor {
 public:
  int32_t position = 0;
  bool moving = false;
  bool powered = false;
  uint8_t phase = 0;

  void moveTo(int32_t destination, uint32_t now) {
    target = destination;
    moving = target != position;
    if (moving) powered = true;
    lastStep = now;
  }

  void tick(uint32_t now) {
    if (!moving || uint32_t(now - lastStep) < 3) return;
    lastStep = now;
    // Keep the last phase for a full interval; never catch up in a burst.
    if (position == target) {
      moving = false;
      return;
    }
    const int direction = target > position ? 1 : -1;
    phase = (phase + direction + 8) % 8;
    position += direction;
  }

  void release() {
    moving = powered = false;
    target = position;
  }

 private:
  int32_t target = 0;
  uint32_t lastStep = 0;
};

struct Settings {
  uint16_t shots;
  double spacingMm;
  uint32_t settleMs;
  uint32_t exposureMs;
  uint8_t irFrames;
};

inline bool calibrated(double stepsPerMm, double travelMm) {
  return isfinite(stepsPerMm) && isfinite(travelMm) &&
         stepsPerMm > 0 && travelMm > 0 &&
         stepsPerMm * travelMm <= 2000000;
}

inline bool fits(const Settings& s, double stepsPerMm, double travelMm,
                 int32_t position) {
  if (!calibrated(stepsPerMm, travelMm) || position < 0 ||
      s.shots < 1 || s.shots > 500 || !isfinite(s.spacingMm) ||
      s.spacingMm < 0.001 || s.spacingMm > 20 ||
      s.settleMs > 60000 || s.exposureMs < 100 || s.exposureMs > 120000 ||
      s.irFrames < 1 || s.irFrames > 5) return false;
  if (s.shots > 1 && s.spacingMm * stepsPerMm < 1) return false;
  const double distance = (s.shots - 1) * s.spacingMm;
  return position / stepsPerMm + distance <= travelMm &&
         position + lround(distance * stepsPerMm) <= floor(travelMm * stepsPerMm);
}

class Series {
 public:
  enum State { Idle, Settling, Sending, Exposing, Moving, Done, Stopped };
  State state = Idle;
  Settings settings = {5, 0.2, 750, 1500, 3};
  uint16_t sent = 0;

  bool busy() const {
    return state == Settling || state == Sending ||
           state == Exposing || state == Moving;
  }

  bool start(const Settings& next, double stepsPerMm, double travelMm,
             Motor& motor, uint32_t now) {
    if (busy() || motor.moving || !fits(next, stepsPerMm, travelMm, motor.position))
      return false;
    settings = next;
    scale = stepsPerMm;
    origin = motor.position;
    sent = 0;
    state = Settling;
    since = now;
    return true;
  }

  // True requests exactly one IR burst. The caller starts it before the next tick.
  bool tick(uint32_t now, Motor& motor, bool irBusy) {
    switch (state) {
      case Settling:
        if (uint32_t(now - since) >= settings.settleMs) {
          state = Sending;
          return true;
        }
        break;
      case Sending:
        if (!irBusy) {
          ++sent;
          since = now;
          state = Exposing;
        }
        break;
      case Exposing:
        if (uint32_t(now - since) >= settings.exposureMs) {
          if (sent == settings.shots) {
            state = Done;
          } else {
            // Round each absolute destination, not each individual increment.
            motor.moveTo(origin + lround(sent * settings.spacingMm * scale), now);
            state = Moving;
          }
        }
        break;
      case Moving:
        if (!motor.moving) {
          state = Settling;
          since = now;
        }
        break;
      default:
        break;
    }
    return false;
  }

  void stop() { state = Stopped; }

  const char* name() const {
    switch (state) {
      case Idle: return "gotowy";
      case Settling: return "stabilizacja";
      case Sending: return "nadawanie IR";
      case Exposing: return "ekspozycja i zapis";
      case Moving: return "ruch";
      case Done: return "koniec";
      case Stopped: return "STOP";
    }
    return "nieznany stan";
  }

 private:
  double scale = 0;
  int32_t origin = 0;
  uint32_t since = 0;
};

}  // namespace slider
