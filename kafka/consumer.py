from kafka import KafkaProducer, KafkaConsumer


# Kafka broker address
bootstrap_servers = ['localhost:9092']

# Create Kafka consumer
# Only for latest message
# consumer = KafkaConsumer('test', bootstrap_servers=bootstrap_servers)

# IF wanted to fetch from beginning then use below
consumer = KafkaConsumer(
    'test',
    bootstrap_servers=bootstrap_servers,
    auto_offset_reset='earliest'
)

# Read messages from the topic
for message in consumer:
    print(message.value.decode('utf-8'))
