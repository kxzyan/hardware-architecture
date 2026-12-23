const byte B_PIN = 2, BUZZ = 8;
unsigned long tA, tB;
bool alarmB = false;

void setup() {
  pinMode(B_PIN, INPUT);
  pinMode(BUZZ, OUTPUT);
  Serial.begin(115200);
  Serial.println(F("time_ms,raw_a,voltage_a,alarm_b,sensor_a_ok"));
  tA = tB = millis();
}

void loop() {
  unsigned long now = millis();
  // Сначала B, чтобы при совпадении таймеров в CSV попало новое состояние.
  if (now - tB >= 50UL) {
    tB += 50UL;
    bool state = digitalRead(B_PIN) == HIGH;
    if (state != alarmB) {
      alarmB = state;
      if (alarmB) tone(BUZZ, 1500);
      else noTone(BUZZ);
    }
  }
  if (now - tA >= 500UL) {
    tA += 500UL;
    int raw = analogRead(A0);
    Serial.print(now); Serial.print(',');
    Serial.print(raw); Serial.print(',');
    Serial.print(raw * 5.0 / 1023.0, 3); Serial.print(',');
    Serial.print(alarmB); Serial.print(',');
    Serial.println(raw > 0 && raw < 1023);
  }
}
