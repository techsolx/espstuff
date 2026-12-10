import dht
import machine
import time

sensor = dht.DHT11(machine.Pin(4))

while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        if isinstance(t, int) and isinstance(h, int):
            print(f"Temp C: {t}, Humidity %: {h}")
        else:
            print("Invalid sensor readings.")
    except OSError:
        print("Failed to read sensor.")
    time.sleep(30)
