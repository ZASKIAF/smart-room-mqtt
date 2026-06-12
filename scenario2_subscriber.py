import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPICS = [
    ("smartroom/temperature", 0),
    ("smartroom/humidity", 1),
    ("smartroom/motion", 2),
]

def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Connected to broker")
    for topic, qos in TOPICS:
        client.subscribe(topic, qos)
        print(f"Subscribed to {topic} with QoS {qos}")

def on_message(client, userdata, msg):
    print(f"[QoS {msg.qos}] Topic: {msg.topic} | Message: {msg.payload.decode()}")
    print("-" * 40)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, 60)

print("Waiting for messages...")
client.loop_forever()