import paho.mqtt.client as mqtt
import time

BROKER = "localhost"
PORT = 1883

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, PORT, 60)

messages = [
    ("smartroom/temperature", "Temp = 28 C", 0),
    ("smartroom/humidity", "Humidity = 65%", 1),
    ("smartroom/motion", "Motion = Detected", 2),
]

for topic, msg, qos in messages:
    client.publish(topic, msg, qos=qos)
    print(f"[QoS {qos}] Published to {topic}: {msg}")
    time.sleep(1)

client.disconnect()