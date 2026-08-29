import serial
import csv
import time
from datetime import datetime

PORT = "COM3"
BAUD = 9600
OUTPUT_FILE = "air_quality_log.csv"

ser = serial.Serial(PORT, BAUD, timeout=1)

time.sleep(2)

with open(OUTPUT_FILE, "a", newline="") as file:
    writer = csv.writer(file)

    if file.tell() == 0:
        writer.writerow([
            "timestamp",
            "millis",
            "gas_raw",
            "dust_raw",
            "dust_voltage"
        ])

    print("AIR LOGGER STARTED")
    print("Press CTRL+C to stop.")

    try:
        while True:
            line = ser.readline().decode(errors="ignore").strip()

            if not line:
                continue

            if line.startswith("millis"):
                continue

            parts = line.split(",")

            if len(parts) == 4:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                writer.writerow([
                    timestamp,
                    parts[0],
                    parts[1],
                    parts[2],
                    parts[3]
                ])

                file.flush()

                print(
                    timestamp,
                    "| Gas:", parts[1],
                    "| Dust:", parts[2],
                    "| Voltage:", parts[3]
                )

    except KeyboardInterrupt:
        print("Logging stopped.")

ser.close()