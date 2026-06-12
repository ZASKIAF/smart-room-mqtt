import paho.mqtt.client as mqtt
import time

BROKER = "localhost"
PORT = 1883

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, PORT, 60)

data = [
    ("smartroom/livingroom/temperature", "Temp = 27 C"),
    ("smartroom/livingroom/humidity", "Humidity = 60%"),
    ("smartroom/bedroom/temperature", "Temp = 25 C"),
    ("smartroom/bedroom/light", "Light = OFF"),
    ("smartroom/kitchen/gas", "Gas = Normal"),
]

for topic, msg in data:
    client.publish(topic, msg)
    print(f"Published to {topic}: {msg}")
    time.sleep(0.5)

client.disconnect()