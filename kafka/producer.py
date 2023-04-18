from kafka import KafkaProducer
from kafka.errors import KafkaError

# Kafka broker address
bootstrap_servers = ['localhost:9092']

# Create Kafka producer
producer = KafkaProducer(bootstrap_servers=bootstrap_servers)

# Send a message to a topic
try:
    for i in range(1,100):
        producer.send('test', str(i).encode())
        print("Message sent successfully!")
except KafkaError as e:
    print("Failed to send message: {}".format(e))
finally:
    producer.flush()
