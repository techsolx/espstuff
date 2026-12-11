#! /usr/bin/env python3
from dht import DHT11
from time import sleep
from umqtt.simple import MQTTClient
import machine
import network
import ubinascii

MQTT_SERVER = "docbox.49house.internal"
TOPIC = b"temp_humidity"
HARDWARE_ID = "ESP8266_DHT11"
PIN = 4  # to use on esp
SSID = "NetOne"
PASSWORD = "Only4John&Nic"
MQTT_USER = "IOT"
MQTT_PASS = ")nly4IOT"

machine_id = ubinascii.hexlify(machine.unique_id()).decode("ascii")
client_id = machine_id + "_" + HARDWARE_ID
sensor = DHT11(machine.Pin(PIN))


def wifi_connect(ssid, password):
    sta_if = network.WLAN(network.WLAN.IF_STA)
    if not sta_if.isconnected():
        print(f"connecting to network...{SSID}")
        sta_if.active(True)
        sta_if.connect(ssid, password)
        while not sta_if.isconnected():
            pass

    print(f"network config: {sta_if.ifconfig()}")
    return True


def mqtt_connect(client_id, mqtt_server, user, password):
    from umqtt.simple import MQTTClient

    client = MQTTClient(client_id, mqtt_server, user, password)
    client.connect()  # Connect to MQTT broker


def restart_and_reconnect(error):
    print(f"Failed to connect: {error}. Trying to reconnect...")
    sleep(10)
    machine.reset()


def measure_dht11(sensor):
    sensor.measure()
    t = sensor.temperature()
    h = sensor.humidity()
    if isinstance(t, int) and isinstance(h, int):
        return t, h

    return sensor


def main():
    try:
        client = wifi_connect(SSID, PASSWORD)
    except OSError as err:
        restart_and_reconnect(err)
    try:
        t, h = measure_dht11(sensor)
        print(t, h)
    except OSError:
        print("Failed to read sensor.")
        restart_and_reconnect(sensor)


if __name__ == "__main__":
    main()
#    try:
#        sensor.measure()
#        t = sensor.temperature()
#        h = sensor.humidity()
#        if isinstance(t, int) and isinstance(h, int):
#            msg = f"{t},{h}"
#            client.publish(TOPIC, msg)  # Publish sensor data to MQTT topic
#            print(msg)
#        else:
#            print("Invalid sensor readings.")
#    except OSError:
#        print("Failed to read sensor.")
#    sleep(30)
