# Hardware and Wiring

## OLED display

| OLED pin | Arduino Nano |
|---|---|
| GND | GND |
| VCC | 5V |
| SCL | A5 |
| SDA | A4 |

The OLED was detected at I2C address `0x3C`.

## MQ-series gas/smoke sensor

| Module pin | Arduino Nano |
|---|---|
| VCC | 5V |
| GND | GND |
| AO | A0 |
| DO | Not used |

## Optical dust sensor

The build uses a GP2Y1010AU0F-style optical dust sensor.

| Sensor pin | Function | Connection |
|---|---|---|
| 1 | V-LED | 5V through 150 Ω resistor; 220 µF capacitor to ground |
| 2 | LED-GND | GND |
| 3 | LED control | D2 |
| 4 | S-GND | GND |
| 5 | Vo | A1 |
| 6 | Vcc | 5V |

Cable colors are not assumed because they can vary between harnesses.

## Important measurement note

The repository reports the gas and dust signals as **raw/relative sensor responses**. They are not presented as certified ppm or PM2.5 concentrations because the prototype was not calibrated against a certified reference instrument.
