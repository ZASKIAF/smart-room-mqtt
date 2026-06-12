import paho.mqtt.client as mqtt

BROKER = "localhost"
PORT = 1883
TOPIC = "smartroom/temperature"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.connect(BROKER, PORT, 60)

message = "Temperature = 28 C"

client.publish(TOPIC, message)

print("Message sent:")
print(message)

client.disconnect()