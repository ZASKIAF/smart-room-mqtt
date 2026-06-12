import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPICS = [
    "smartroom/livingroom/temperature",
    "smartroom/livingroom/humidity",
    "smartroom/bedroom/temperature",
    "smartroom/bedroom/light",
    "smartroom/kitchen/gas",
]

def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Connected to broker")
    for topic in TOPICS:
        client.subscribe(topic)
    print("Subscribed to all room topics")

def on_message(client, userdata, msg):
    print(f"Topic: {msg.topic}")
    print(f"Message: {msg.payload.decode()}")
    print("-" * 40)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, 60)

print("Waiting for messages...")
client.loop_forever()