# Kafka Tutorial: Real-Time Log Processing

This tutorial demonstrates Kafka basics using a simple log processing system.

## What You'll Learn
- Creating Kafka topics
- Producing messages to Kafka
- Consuming messages from Kafka
- Basic data streaming concepts

## Architecture
```
Log Generator (Producer) → Kafka Topic → Log Processor (Consumer)
```

## Prerequisites
- Kafka running on localhost:9092
- Zookeeper running on localhost:2181
- Python 3.x installed

## Setup

1. Install Python Kafka client:
```bash
pip install kafka-python
```

2. Create the Kafka topic:
```bash
cd C:\kafka
.\bin\windows\kafka-topics.bat --create --topic application-logs --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
```

3. List topics to verify:
```bash
.\bin\windows\kafka-topics.bat --list --bootstrap-server localhost:9092
```

## Running the Tutorial

### Terminal 1: Start Log Producer
```bash
python log_producer.py
```

### Terminal 2: Start Log Consumer
```bash
python log_consumer.py
```

### Terminal 3: View Messages in Kafka Console
```bash
cd C:\kafka
.\bin\windows\kafka-console-consumer.bat --topic application-logs --from-beginning --bootstrap-server localhost:9092
```

## What's Happening?
1. **Producer** generates fake application logs (INFO, WARNING, ERROR)
2. **Kafka** stores messages in the `application-logs` topic
3. **Consumer** reads and processes logs (counts errors, warnings)

## Next Steps
- Modify the producer to read real log files
- Add more consumers to process different log levels
- Implement log filtering and alerting
- Try consumer groups for parallel processing
