# Apache Kafka Learning Project

A comprehensive hands-on project for learning Apache Kafka, Kafka Connect, and data integration patterns.

## 🎯 Project Overview

This project demonstrates:
- Apache Kafka setup and configuration
- Producer and consumer patterns
- Kafka Connect for data integration
- Real-time data streaming to databases
- Docker-based Apache Atlas integration

## 📁 Project Structure

```
.
├── README.md                      # This file
├── apache-atlas-setup-guide.md    # Apache Atlas integration guide
├── docker-compose.yml             # Docker setup for Atlas
├── kafka-tutorial/                # Basic Kafka producer/consumer examples
│   ├── README.md
│   ├── log_producer.py           # Python log producer
│   ├── log_consumer.py           # Python log consumer with statistics
│   ├── requirements.txt
│   └── setup.bat
└── kafka-connect-tutorial/        # Kafka Connect integration examples
    ├── README.md
    ├── SQLITE-SUCCESS-SUMMARY.md # Complete setup summary
    ├── INSTALL-JDBC-CONNECTOR.md
    ├── REST-API-examples.md
    ├── SUPPORTED-DATABASES.md
    └── *.properties              # Various connector configurations
```

## 🚀 Quick Start

### Prerequisites

- Java 8 or higher
- Apache Kafka 3.7.1 (included in setup)
- Python 3.x (for producer/consumer examples)
- SQLite (optional, for database integration)

### 1. Download and Extract Kafka

```powershell
# Download Kafka 3.7.1
Invoke-WebRequest -Uri "https://archive.apache.org/dist/kafka/3.7.1/kafka_2.13-3.7.1.tgz" -OutFile "kafka.tgz"

# Extract (Windows)
tar -xzf kafka.tgz

# Rename to kafka
Rename-Item -Path "kafka_2.13-3.7.1" -NewName "kafka"
```

### 2. Start Zookeeper

```powershell
cd kafka
.\bin\windows\zookeeper-server-start.bat .\config\zookeeper.properties
```

### 3. Start Kafka Broker

In a new terminal:
```powershell
cd kafka
.\bin\windows\kafka-server-start.bat .\config\server.properties
```

### 4. Create a Topic

```powershell
.\bin\windows\kafka-topics.bat --create --topic test-topic --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1
```

### 5. Test with Console Producer/Consumer

**Producer:**
```powershell
.\bin\windows\kafka-console-producer.bat --broker-list localhost:9092 --topic test-topic
```

**Consumer:**
```powershell
.\bin\windows\kafka-console-consumer.bat --bootstrap-server localhost:9092 --topic test-topic --from-beginning
```

## 📚 Tutorials

### 1. Basic Producer/Consumer (Python)

See [kafka-tutorial/README.md](kafka-tutorial/README.md) for a complete Python-based log processing example with:
- Realistic log generation
- JSON message format
- Consumer statistics tracking
- Error monitoring

### 2. Kafka Connect Integration

See [kafka-connect-tutorial/README.md](kafka-connect-tutorial/README.md) for:
- File sink connector setup
- JDBC sink connector for databases
- REST API management
- SQLite integration example

### 3. Apache Atlas Integration

See [apache-atlas-setup-guide.md](apache-atlas-setup-guide.md) for metadata management and data lineage tracking.

## 🔧 Configuration

### Default Ports

- Zookeeper: `2181`
- Kafka Broker: `9092`
- Kafka Connect: `8083`
- Apache Atlas: `21000`

### Important Directories

```
kafka/
├── config/          # Configuration files
├── bin/windows/     # Windows scripts
├── logs/            # Log files
└── plugins/         # Kafka Connect plugins
```

## 🎓 Key Concepts Covered

### Kafka Fundamentals
- Topics and partitions
- Producers and consumers
- Consumer groups
- Message retention

### Kafka Connect
- Standalone vs. distributed mode
- Source and sink connectors
- Converters (JSON, Avro, String)
- Single Message Transforms (SMTs)
- REST API management

### Data Integration Patterns
- Stream processing
- Real-time ETL
- Database change data capture (CDC)
- File-based integration

## 📊 Example Use Cases

1. **Application Log Processing**
   - Collect logs from multiple services
   - Real-time error monitoring
   - Log aggregation and analysis

2. **Database Replication**
   - Stream changes from database to Kafka
   - Sync data across multiple databases
   - Backup and archival

3. **Event-Driven Architecture**
   - Microservices communication
   - Asynchronous processing
   - Event sourcing

## 🛠️ Troubleshooting

### Common Issues

**Port Already in Use**
```powershell
# Check what's using the port
netstat -ano | findstr :9092
# Kill the process if needed
Stop-Process -Id <PID> -Force
```

**Stale Zookeeper Data**
```powershell
# Clean up logs and temp data
Remove-Item -Path "C:\kafka\logs\*" -Recurse -Force
Remove-Item -Path "C:\tmp\*" -Recurse -Force
```

**Connector Not Loading**
```powershell
# Verify plugin.path in connect-standalone.properties
# Check connector plugins available
Invoke-RestMethod -Uri "http://localhost:8083/connector-plugins" -Method GET
```

## 🔗 Useful Commands

### Topic Management
```powershell
# List topics
.\kafka-topics.bat --list --bootstrap-server localhost:9092

# Describe topic
.\kafka-topics.bat --describe --topic <topic-name> --bootstrap-server localhost:9092

# Delete topic
.\kafka-topics.bat --delete --topic <topic-name> --bootstrap-server localhost:9092
```

### Connector Management
```powershell
# List connectors
Invoke-RestMethod -Uri "http://localhost:8083/connectors" -Method GET

# Check connector status
Invoke-RestMethod -Uri "http://localhost:8083/connectors/<name>/status" -Method GET

# Delete connector
Invoke-RestMethod -Uri "http://localhost:8083/connectors/<name>" -Method DELETE
```

## 📖 Additional Resources

- [Apache Kafka Documentation](https://kafka.apache.org/documentation/)
- [Confluent Kafka Connect Guide](https://docs.confluent.io/platform/current/connect/index.html)
- [Kafka Python Client](https://kafka-python.readthedocs.io/)

## 🤝 Contributing

This is a learning project. Feel free to:
- Fork and experiment
- Add new examples
- Improve documentation
- Share your learnings

## 📝 License

This project is open source and available for educational purposes.

## ⚠️ Notes

- This setup is for **learning and development** only
- For production use, consider:
  - Kafka cluster setup (multiple brokers)
  - Security configuration (SSL/SASL)
  - Monitoring and alerting
  - Backup and disaster recovery
  - Schema Registry for message schemas

---

**Happy Streaming! 🚀**
