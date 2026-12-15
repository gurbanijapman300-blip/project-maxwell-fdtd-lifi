// Project Maxwell: Li-Fi Photodiode Receiver Telemetry
// Hardware: Arduino Nano (10-bit ADC, 5.0V ref -> 4.88 mV/step)
// Photodiode across 6.83 MOhm load resistor connected to pin A0

const int PHOTODIODE_PIN = A0;
const float V_REF = 5.0;
const int ADC_MAX = 1023;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int rawADC = analogRead(PHOTODIODE_PIN);
  float voltage = rawADC * (V_REF / ADC_MAX);

  Serial.print("ADC: ");
  Serial.print(rawADC);
  Serial.print(" | Voltage: ");
  Serial.print(voltage, 3);
  Serial.println(" V");

  delay(200);
}
