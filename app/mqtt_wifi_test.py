import time
from umqtt.simple import MQTTClient
import ubinascii
import machine
import micropython
import network
import esp
import gc

esp.osdebug(None)
gc.collect()

ssid = "NetOne"
password = "Only4John&Nic"
mqtt_server = "docbox.49house.internal"
# mqtt_user = 'REPLACE_WITH_YOUR_MQTT_USERNAME'
# mqtt_pass = 'REPLACE_WITH_YOUR_MQTT_PASSWORD'

client_id = ubinascii.hexlify(machine.unique_id())
topic_sub = b"notification"
topic_pub = b"hello"

last_message = 0
message_interval = 5
counter = 0

station = network.WLAN(network.STA_IF)

station.active(True)
station.connect(ssid, password)

while station.isconnected() == False:
    pass

print("Connection successful")
print(station.ifconfig())
