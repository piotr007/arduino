#pragma once

#include <stdio.h>
#include <string.h>
#include <strings.h>
#include <stdlib.h>

namespace slider {

class Request {
 public:
  char method[8] = {};
  char path[48] = {};
  char body[161] = {};
  bool controlHeader = false;
  bool complete = false;
  int error = 0;

  void reset() {
    headerSize = bodySize = contentLength = 0;
    headersDone = complete = controlHeader = false;
    error = 0;
    body[0] = '\0';
  }

  void feed(char c) {
    if (complete || error) return;
    if (!headersDone) {
      if (headerSize == sizeof(headers) - 1) { error = 431; return; }
      headers[headerSize++] = c;
      headers[headerSize] = '\0';
      if (c == '\0') { error = 400; return; }
      if (headerSize >= 4 && !strcmp(headers + headerSize - 4, "\r\n\r\n")) {
        parseHeaders();
        headersDone = true;
        complete = !error && contentLength == 0;
      }
    } else {
      if (c == '\0' || c == '\r' || c == '\n') { error = 400; return; }
      body[bodySize++] = c;
      body[bodySize] = '\0';
      complete = bodySize == contentLength;
    }
  }

 private:
  char headers[2049] = {};
  size_t headerSize = 0, bodySize = 0, contentLength = 0;
  bool headersDone = false;

  void parseHeaders() {
    char* end = strstr(headers, "\r\n");
    *end = '\0';
    char version[16], extra;
    if (sscanf(headers, "%7s %47s %15s%c", method, path, version, &extra) != 3 ||
        (strcmp(version, "HTTP/1.1") && strcmp(version, "HTTP/1.0"))) {
      error = 400;
      return;
    }
    bool lengthSeen = false;
    for (char* line = end + 2; *line; line = end + 2) {
      end = strstr(line, "\r\n");
      if (!end) { error = 400; return; }
      if (end == line) break;
      *end = '\0';
      char* colon = strchr(line, ':');
      if (!colon) { error = 400; return; }
      *colon = '\0';
      const char* value = colon + 1;
      while (*value == ' ' || *value == '\t') ++value;
      if (!strcasecmp(line, "Content-Length")) {
        if (lengthSeen || !*value) { error = 400; return; }
        lengthSeen = true;
        for (; *value; ++value) {
          if (*value < '0' || *value > '9') { error = 400; return; }
          contentLength = contentLength * 10 + (*value - '0');
          if (contentLength >= sizeof(body)) { error = 413; return; }
        }
      } else if (!strcasecmp(line, "Transfer-Encoding")) {
        error = 400;
        return;
      } else if (!strcasecmp(line, "X-Slider-Control")) {
        controlHeader = !strcmp(value, "1");
      }
    }
  }
};

}  // namespace slider
