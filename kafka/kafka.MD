start zoopkeeper client first 
```bash
.\bin\windows\zookeeper-server-start.bat .\config\zookeeper.properties
```

start server:
```bash
.\bin\windows\kafka-server-start.bat .\config\server.properties
```

create topics: cd bin and cd windows
```bash
kafka-topics.bat --create --bootstrap-server localhost:9092 --topic test2
```

start producer:
```bash
kafka-console-producer.bat --broker-list localhost:9092 --topic test
```
start consumer:
```bash
kafka-console-consumer.bat --topic test2 --bootstrap-server localhost:9092 --from-beginning
```
add message in producer it will be visible in consumer

```bash
.\bin\windows\kafka-log-dirs.bat --bootstrap-server localhost:9092 --describe --topic-list test
```
In the above command, the --topic-list option specifies the name of the topic for which 
you want to get the storage usage. The --describe option shows detailed information about 
the log directories on the Kafka broker, including the size and usage of each log directory.
The output of the command will include information about the log directories that store 
the data for the specified topic, including the total size and usage of each log directory


```bash
.\bin\windows\kafka-consumer-groups.bat --bootstrap-server localhost:9092 --list
```
To get a list of all consumer groups in a Kafka cluster, you can use 
the kafka-consumer-groups command-line tool that comes with the Kafka installation.

