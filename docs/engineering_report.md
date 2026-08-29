# Engineering Report: Arduino Room Air Monitor

## 1. Design Problem

This project investigates whether an inexpensive embedded system can continuously record changes in indoor air-sensor response and preserve those measurements for later analysis.

The goal was not to create a certified air-quality instrument. Instead, the goal was to build and validate a complete engineering pipeline from physical sensing to stored and visualized data.

## 2. Requirements

The prototype was designed to:

1. acquire readings from two different sensor types;
2. display current readings locally;
3. transmit measurements to a computer over USB serial;
4. record timestamps and measurements automatically;
5. preserve data in a reusable CSV format;
6. generate plots and summary statistics from the collected data.

## 3. Hardware

The controller is an Arduino Nano. An MQ-series module provides a relative gas/smoke response through analog pin A0. A GP2Y1010AU0F-style optical dust sensor provides an analog signal through A1, while its internal LED is controlled through D2. A 0.96-inch I2C OLED provides live feedback using A4/SDA and A5/SCL.

## 4. Software

The embedded firmware performs sensor acquisition, handles the dust sensor LED timing, updates the OLED, and sends comma-separated measurements over serial.

The Python logger listens to COM3 at 9600 baud and appends records to `air_quality_log.csv`. Each row stores:

- computer timestamp;
- Arduino elapsed milliseconds;
- gas raw ADC value;
- dust raw ADC value;
- calculated dust-signal voltage.

A separate Matplotlib dashboard visualizes recent measurements in real time.

## 5. Data Collection

The final repository contains **1,948 measurements**.

Because data collection was stopped and restarted, the file contains multiple sessions. The analysis script detects any time gap greater than 60 seconds as the start of a new session.

The largest continuous session contains **1,935 readings** and lasted approximately **163.2 minutes**.

This approach keeps the original data intact instead of deleting inconvenient gaps.

## 6. Initial Analysis

### Main-session gas response

- Mean: 11.16
- Minimum: 7
- Maximum: 15
- Standard deviation: 1.06

### Main-session dust response

- Mean raw value: 5.68
- Minimum raw value: 0
- Maximum raw value: 55
- Mean calculated signal voltage: 0.028 V

The plots show that the gas signal remained comparatively stable during much of the session, while the optical dust signal contained larger short-duration variations.

These observations describe the recorded sensor signals only. Without reference calibration, they cannot establish true pollutant concentration.

## 7. Debugging and Iteration

The project required multiple hardware and software debugging steps.

The OLED initially had to be isolated from the rest of the circuit. An I2C scanner confirmed that the display responded at address `0x3C`, allowing the display subsystem to be verified independently.

The dust sensor later produced analog readings near the top of the ADC range. The sensor connections were traced and corrected, which returned the signal to a plausible range.

The computer-side logger also introduced a serial-port constraint: Windows allows only one process to own COM3 at a time. Therefore the current logger and dashboard cannot be run simultaneously.

These failures became useful engineering checkpoints because each problem was isolated to a specific subsystem instead of changing the entire circuit at once.

## 8. Limitations

The largest limitation is calibration. Raw MQ values and the optical sensor output are not equivalent to certified ppm or PM2.5 measurements.

Additional limitations include sensor warm-up, environmental sensitivity, noise, breadboard connections, limited experiment labeling, and the absence of a reference instrument.

## 9. Next Revision

A stronger second revision would add temperature/humidity measurement, controlled event labels, calibration against a reference monitor, wireless storage, a permanent enclosure, and a combined dashboard/logger program.

## 10. Conclusion

The project successfully demonstrates an end-to-end embedded sensing system: physical sensors are sampled by a microcontroller, measurements are displayed locally, transmitted over serial, stored automatically, and processed into reusable engineering data.

The most important outcome is not a single air-quality number, but the successful construction and debugging of the complete hardware-to-data pipeline.
