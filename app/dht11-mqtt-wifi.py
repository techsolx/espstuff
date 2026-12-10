#! /usr/bin/env python3
from dht import DHT11
from machine import Pin
from time import sleep
from umqtt.simple import MQTTClient
import esp
import gc
import network
import ubinascii

esp.osdebug(None)
gc.collect()

MQTT_SERVER = "docbox.49house.internal"
TOPIC = b"temp_humidity"
HARDWARE_ID = "ESP8266_DHT11"
SSID = "NetOne"
PASSWORD = "Only4John&Nic"
MQTT_USER = "IOT"
MQTT_PASS = ")nly4IOT"

machine_id = ubinascii.hexlify(machine.unique_id()).decode("ascii")
client_id = machine_id + "_" + HARDWARE_ID

client = MQTTClient(client_id, MQTT_SERVER)
client.connect()  # Connect to MQTT broker
sensor = DHT11(machine.Pin(4))
station = network.WLAN(network.STA_IF)


def do_connect(ssid, password):
    import network

    sta_if = network.WLAN(network.WLAN.IF_STA)
    if not sta_if.isconnected():
        print(f"connecting to network...{SSID}")
        sta_if.active(True)
        sta_if.connect(ssid, password)
        while not sta_if.isconnected():
            pass

    print(f"network config: {sta_if.ifconfig()}")
    return True


do_connect(SSID, PASSWORD)

while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        if isinstance(t, int) and isinstance(h, int):
            msg = f"{t},{h}"
            client.publish(TOPIC, msg)  # Publish sensor data to MQTT topic
            print(msg)
        else:
            print("Invalid sensor readings.")
    except OSError:
        print("Failed to read sensor.")
    sleep(30)
