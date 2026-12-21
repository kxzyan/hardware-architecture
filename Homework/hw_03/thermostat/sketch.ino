const byte LED = 9, BUZZ = 8, N = 8;
unsigned long tick = 0;
int windowADC[N] = {};
byte pos = 0, countADC = 0;
long total = 0;
bool heat = false;

void setup() {
  pinMode(LED, OUTPUT);
  pinMode(BUZZ, OUTPUT);
  Serial.begin(115200);
  Serial.println(F("time_ms,raw,voltage,temp_c,heater,sensor_ok"));
  tick = millis();
}

void loop() {
  unsigned long now = millis();
  if (now - tick < 250UL) return;
  tick += 250UL;
  int raw = analogRead(A0);
  bool ok = raw != 0 && raw != 1023;
  float volts = 0, temp = 0;
  if (!ok) {
    heat = false;
    total = pos = countADC = 0;
  } else {
    if (countADC == N) total -= windowADC[pos];
    else ++countADC;
    windowADC[pos] = raw;
    total += raw;
    pos = (pos + 1) % N;
    volts = (total / float(countADC)) * 5.0 / 1023.0;
    temp = (volts - 1.0) * 100.0 / 3.0;
    if (temp < 40) heat = true;
    if (temp > 45) heat = false;
  }
  digitalWrite(LED, heat ? HIGH : LOW);
  if (heat) tone(BUZZ, 1000);
  else noTone(BUZZ);
  Serial.print(now); Serial.print(',');
  Serial.print(raw); Serial.print(',');
  if (ok) Serial.print(volts, 3);
  Serial.print(',');
  if (ok) Serial.print(temp, 2);
  Serial.print(',');
  Serial.print(heat); Serial.print(',');
  Serial.println(ok);
}
