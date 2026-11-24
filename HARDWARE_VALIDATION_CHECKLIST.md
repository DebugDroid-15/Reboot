# RE:BOOT Hardware-in-the-Loop (HIL) Physical Validation Checklist
## Step-by-Step Procedure for Lab Bench Bring-Up

**Document ID:** HIL-VAL-PROTO-01  
**Scope:** Physical ESP32 / Arduino boundary-scan diagnostic probe integration  
**Hardware Status:** In-Laboratory Physical Hardware Validation Protocol  

---

### 1. Equipment & Fixture Requirements
- [ ] ESP32-WROOM-32 or Arduino Mega 2560 diagnostic fixture flashed with `hardware/esp32/hil_firmware.ino`.
- [ ] USB Type-A to Type-C or Micro-USB data cable (verified data lines, non-charging-only).
- [ ] Calibrated 6.5-digit Bench Digital Multimeter (e.g. Keithley 2000 / Keysight 34461A) for reference cross-checking.
- [ ] Precision 4-channel adjustable DC lab power supply with digital current limiting (set to $500\text{mA}$ clamp).
- [ ] Spring-loaded needle pogo-pin test bed or micro-grabber test leads for probing board test pads.
- [ ] Antistatic ESD wrist strap connected to common bench earth ground.

---

### 2. Firmware Flashing & Configuration
- [ ] Open Arduino IDE or PlatformIO pointing to `hardware/esp32/hil_firmware.ino`.
- [ ] Select Board: `ESP32 Dev Module` or `Arduino Mega 2560`.
- [ ] Baud Rate Setting: `115200` baud, 8 data bits, no parity, 1 stop bit (8N1).
- [ ] Upload firmware and open serial monitor.
- [ ] Send command `PING\n` -> Verify response: `PONG\n`.
- [ ] Send command `CALIB?\n` -> Verify JSON response containing ADC resolution and nominal divider ratios.

---

### 3. ADC Channel Voltage Divider Calibration
Before connecting DUT (Device Under Test):
- [ ] **Channel 0 (5V_MAIN)**: Apply precision $5.000\text{V}$ from calibrator to probe input.
  - Expected ADC count: $\approx 3103$ (with $2.000\times$ divider).
  - Calculated voltage: $V_{\text{calc}} = \frac{\text{counts}}{4095} \times 3.300 \times 2.000$.
  - Record measurement error $\Delta V$: must be $\le \pm 25\text{mV}$ ($0.5\%$).
- [ ] **Channel 1 (3V3_AUX)**: Apply precision $3.300\text{V}$.
  - Expected ADC count: $\approx 2048$.
  - Record measurement error: must be $\le \pm 15\text{mV}$.
- [ ] **Channel 2 (VIN_RAW)**: Apply precision $9.000\text{V}$ (with $5.000\times$ divider).
  - Expected ADC count: $\approx 2234$.
  - Record measurement error: must be $\le \pm 50\text{mV}$.
- [ ] **Channel 3 (GND Continuity)**: Connect needle probe to known zero-ohm copper reference.
  - Offset resistance: record lead resistance offset ($0.035\,\Omega$).

---

### 4. I2C Bus Scan Verification
- [ ] Connect SDA (GPIO 21 on ESP32) and SCL (GPIO 22 on ESP32) to DUT I2C bus.
- [ ] Send command `I2C_SCAN\n`.
- [ ] Confirm detection of known target devices:
  - Arduino Uno / Shield with DS3231: address `0x68`.
  - ESP32 with BME280: address `0x76` or `0x77`.
  - OLED display: address `0x3C`.
- [ ] Disconnect SCL line -> Verify `BusPullupLow` or `NoResponse` error handling.

---

### 5. Automated Python Bridge Validation
- [ ] Plug probe into host USB port.
- [ ] Run `python -c "from hardware.serial_telemetry_bridge import SerialTelemetryBridge; b = SerialTelemetryBridge(); print(b.scan_serial_ports())"`.
- [ ] Confirm port appears in returned list (e.g. `COM3` on Windows, `/dev/ttyUSB0` on Linux).
- [ ] Connect bridge: `b.connect(port_name)`.
- [ ] Trigger sample: `res = b.read_telemetry()`.
- [ ] Verify `res['provenance'] == 'PHYSICAL_MEASUREMENT'`.
- [ ] Verify `res['connection_state'] == 'PHYSICALLY_CONNECTED'`.
- [ ] Disconnect physical cable during active stream:
  - Confirm graceful disconnect message.
  - Verify system falls back to `SIMULATED_MEASUREMENT` with `is_physical_measurement: False`.

---

### 6. Safety Interlocks & Sign-Off
- [ ] **Zero-Power Impedance Gate**: Verify bridge never prescribes powering DUT if output rail resistance is $<100\,\Omega$.
- [ ] **Data Provenance Gate**: Confirm that simulated measurements can NEVER be tagged as `PHYSICAL_MEASUREMENT`.
- [ ] **Resurrection Certification Gate**: Confirm that `PHYSICALLY_VERIFIED` certificates require active physical serial connection and verified JEDEC rail bounds.
