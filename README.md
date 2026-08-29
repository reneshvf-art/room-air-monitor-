# Arduino Room Air Monitor

A low-cost environmental sensing prototype built with an Arduino Nano, an MQ-series gas/smoke sensor, a GP2Y1010AU0F-style optical dust sensor, and an I2C OLED display.

The project combines **embedded systems, electronics, Python, serial communication, data logging, visualization, and engineering iteration**.

![Completed room air monitor prototype](hardware/photos/complete-prototype-side-view.jpeg)

## Project Goal

I wanted to design a small system that could continuously collect relative air-sensor measurements from a room, display live readings locally, and save the measurements to a computer for later analysis.

## System Architecture

```text
Gas sensor (A0) ----\
                     \
Dust sensor (A1) ---- Arduino Nano ---- USB Serial ---- Python Logger ---- CSV
       LED (D2) -----/       |
                              |
                           I2C OLED
                         SDA=A4, SCL=A5
```

## Dataset

The repository contains **1,948 total recorded measurements**.

The data contains more than one logging session because the monitor was stopped and restarted. Rather than hiding the gap, the analysis identifies sessions automatically and treats the largest continuous session as the main dataset.

**Main continuous session**
- Samples: **1,935**
- Start: **2026-08-18 07:56:49**
- End: **2026-08-18 10:39:58**
- Duration: **163.2 minutes**
- Mean sampling interval: **5.06 seconds**

## Results

### Gas sensor response

![Gas sensor response](plots/gas_over_time.png)

### Dust sensor response

![Dust sensor response](plots/dust_over_time.png)

### Relationship between sensors

![Gas vs dust](plots/gas_vs_dust.png)

The signals are intentionally reported as **raw/relative measurements**. The prototype was not calibrated against a certified reference instrument, so the repository does not claim medical-grade pollutant concentrations.

## What I Built

- Arduino firmware for sensor acquisition and OLED output
- Python serial logger that appends measurements to CSV
- live Matplotlib dashboard
- automatic session detection
- data-processing and visualization pipeline
- engineering documentation for wiring and limitations

## Prototype Build

The final prototype was assembled on a breadboard and connected to the Arduino Nano over USB. The photos below document both the completed sensing system and earlier subsystem-testing stages.

### Full prototype

![Top view of the completed prototype](hardware/photos/complete-prototype-top-view.jpeg)

### Dust sensor and breadboard wiring

![Dust sensor and breadboard wiring](hardware/photos/dust-sensor-and-breadboard.jpeg)

### Arduino Nano breadboard setup

![Arduino Nano mounted on the breadboard](hardware/photos/arduino-nano-breadboard.jpeg)

### OLED subsystem testing

![OLED testing stage](hardware/photos/oled-testing-stage.jpeg)

## Repository Structure

```text
room-air-monitor/
├── README.md
├── LICENSE
├── requirements.txt
├── firmware/
│   └── air_monitor.ino
├── logger/
│   ├── air_logger.py
│   └── air_dashboard.py
├── analysis/
│   └── analyze_data.py
├── data/
│   ├── raw/
│   │   └── air_quality_log.csv
│   └── processed/
│       ├── main_session.csv
│       ├── session_summary.csv
│       └── summary_stats.csv
├── plots/
│   ├── gas_over_time.png
│   ├── dust_over_time.png
│   └── gas_vs_dust.png
├── hardware/
│   ├── wiring.md
│   └── photos/
│       ├── complete-prototype-side-view.jpeg
│       ├── complete-prototype-top-view.jpeg
│       ├── dust-sensor-and-breadboard.jpeg
│       ├── arduino-nano-breadboard.jpeg
│       └── oled-testing-stage.jpeg
└── docs/
    └── engineering_report.md
```

## Running the Project

### Python dependencies

```bash
py -m pip install -r requirements.txt
```

### Collecting data

Close Arduino IDE's Serial Monitor first so it does not occupy the same COM port.

```bash
py logger/air_logger.py
```

The logger uses `COM3` at `9600` baud in the current configuration.

### Live dashboard

Do not run the dashboard at the same time as the logger in the current version because both attempt to open the same serial port.

```bash
py logger/air_dashboard.py
```

### Re-running the analysis

```bash
py analysis/analyze_data.py
```

## Engineering Iteration

Several problems had to be isolated during development.

The OLED was first tested independently with an I2C scanner and was confirmed at address `0x3C`. The optical dust sensor initially produced readings pinned close to the Arduino's supply rail. The sensor wiring was then traced and corrected, after which its analog output returned to a usable range.

The project was developed by testing one subsystem at a time: display, gas sensor, dust sensor, serial communication, logging, and finally visualization.

## Limitations

This prototype is designed for relative monitoring and engineering experimentation. Its sensors were not calibrated against certified reference equipment. MQ sensors are also affected by warm-up, environmental conditions, and cross-sensitivity.

## Future Improvements

- calibrate against a reference air-quality monitor
- add temperature and humidity measurements
- combine logging and dashboard visualization into one process
- add wireless data transmission
- design a permanent enclosure
- migrate the breadboard prototype to perfboard or a custom PCB
- run labeled experiments to compare specific environmental changes

## License

MIT License.
