import serial
import time
from collections import deque
from datetime import datetime

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

PORT = "COM3"
BAUD = 9600

# Keep the last 120 samples on screen
MAX_POINTS = 120

ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)

times = deque(maxlen=MAX_POINTS)
gas_values = deque(maxlen=MAX_POINTS)
dust_values = deque(maxlen=MAX_POINTS)

fig, ax = plt.subplots()

gas_line, = ax.plot([], [], label="Gas Raw")
dust_line, = ax.plot([], [], label="Dust Raw")

ax.set_title("Room Air Monitor")
ax.set_xlabel("Sample")
ax.set_ylabel("Raw Sensor Value")
ax.legend()
ax.grid(True)

status_text = ax.text(
    0.02,
    0.95,
    "",
    transform=ax.transAxes,
    verticalalignment="top"
)

def update(frame):
    # Read until we get a valid sensor line
    line = ser.readline().decode(errors="ignore").strip()

    if not line:
        return gas_line, dust_line, status_text

    if line.startswith("millis"):
        return gas_line, dust_line, status_text

    parts = line.split(",")

    if len(parts) != 4:
        return gas_line, dust_line, status_text

    try:
        millis = int(parts[0])
        gas = int(parts[1])
        dust = int(parts[2])
        voltage = float(parts[3])
    except ValueError:
        return gas_line, dust_line, status_text

    times.append(datetime.now())
    gas_values.append(gas)
    dust_values.append(dust)

    x = list(range(len(gas_values)))

    gas_line.set_data(x, list(gas_values))
    dust_line.set_data(x, list(dust_values))

    ax.relim()
    ax.autoscale_view()

    status_text.set_text(
        f"Gas: {gas}\n"
        f"Dust: {dust}\n"
        f"Dust Voltage: {voltage:.3f} V"
    )

    return gas_line, dust_line, status_text


ani = FuncAnimation(
    fig,
    update,
    interval=500,
    cache_frame_data=False
)

plt.show()

ser.close()