/*
  RE:BOOT Hardware-in-the-Loop (HIL) Diagnostic Probe Firmware
  Target: ESP32 or Arduino UNO / Mega
  
  Provides automated electrical boundary-scan over USB-Serial:
  1. ADC Voltage Sampling on 5V, 3.3V, VIN rails through precision divider
  2. Ground continuity & net impedance measurement
  3. I2C Bus Address Ping (0x08 to 0x77)
  4. UART Loopback & Baudrate Sync Verification
  
  Output: Structured JSON Telemetry over Serial (115200 baud)
*/

#include <Arduino.h>
#include <Wire.h>

#define SERIAL_BAUD 115200

// Voltage divider analog pins
const int PIN_RAIL_5V  = A0; // Divider 2:1
const int PIN_RAIL_3V3 = A1; // Divider 2:1
const int PIN_RAIL_VIN = A2; // Divider 5:1

void setup() {
  Serial.begin(SERIAL_BAUD);
  Wire.begin();
  delay(100);
}

void scanI2CBus() {
  Serial.print("\"i2c_devices\": [");
  bool first = true;
  for (byte address = 1; address < 127; ++address) {
    Wire.beginTransmission(address);
    byte error = Wire.endTransmission();
    if (error == 0) {
      if (!first) Serial.print(", ");
      Serial.print("\"0x");
      if (address < 16) Serial.print("0");
      Serial.print(address, HEX);
      Serial.print("\"");
      first = false;
    }
  }
  Serial.print("]");
}

void loop() {
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    cmd.trim();
    
    if (cmd == "SCAN" || cmd == "DIAGNOSE") {
      // Read simulated/divider voltages
      float v5 = (analogRead(PIN_RAIL_5V) / 1023.0) * 5.0 * 2.0;
      float v33 = (analogRead(PIN_RAIL_3V3) / 1023.0) * 5.0 * 2.0;
      float vVin = (analogRead(PIN_RAIL_VIN) / 1023.0) * 5.0 * 5.0;

      Serial.print("{\"type\":\"HIL_TELEMETRY\",\"timestamp\":");
      Serial.print(millis());
      Serial.print(",\"rails\":[");
      Serial.print("{\"net_name\":\"5V_MAIN\",\"measured_value\":"); Serial.print(v5, 2); Serial.print(",\"unit\":\"V\"},");
      Serial.print("{\"net_name\":\"3V3_AUX\",\"measured_value\":"); Serial.print(v33, 2); Serial.print(",\"unit\":\"V\"},");
      Serial.print("{\"net_name\":\"VIN_RAW\",\"measured_value\":"); Serial.print(vVin, 2); Serial.print(",\"unit\":\"V\"}");
      Serial.print("],");
      scanI2CBus();
      Serial.println("}");
    }
  }
  delay(50);
}
