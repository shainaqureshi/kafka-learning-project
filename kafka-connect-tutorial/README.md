# Kafka Connect Tutorial: Stream Data to Databases

Kafka Connect is a framework for connecting Kafka with external systems like databases, file systems, and cloud storage.

## Architecture

```
Kafka Topic → Kafka Connect (Sink Connector) → Database
```

## What You'll Learn
- Understanding Kafka Connect architecture
- Configuring source and sink connectors
- Streaming data from Kafka to a database
- Monitoring connector status

## Key Concepts

### Source Connector
Imports data FROM external systems INTO Kafka
- Example: Database CDC → Kafka
- Example: File System → Kafka

### Sink Connector
Exports data FROM Kafka INTO external systems
- Example: Kafka → Database (We'll build this!)
- Example: Kafka → S3
- Example: Kafka → Elasticsearch

## Prerequisites
- Kafka 3.7.1 running on localhost:9092
- Zookeeper running
- Database (we'll use file-based storage for simplicity)

## Tutorial: Stream Application Logs to Database

We'll stream logs from Kafka topic to a local file (simulating database storage).

## Components

1. **Kafka Topic**: `application-logs` (already created)
2. **File Sink Connector**: Writes messages to files
3. **Database equivalent**: Files in `./output/` folder

## Setup Steps

### 1. Start Kafka Connect

Kafka Connect comes bundled with Kafka. Start it in standalone mode:

```bash
cd C:\kafka
.\bin\windows\connect-standalone.bat .\config\connect-standalone.properties .\config\connect-file-sink.properties
```

### 2. Or Distributed Mode (for production)

```bash
.\bin\windows\connect-distributed.bat .\config\connect-distributed.properties
```

## Example Connector Configurations

### File Sink Connector (included with Kafka)
Location: `config\connect-file-sink.properties`

### JDBC Sink Connector (for real databases)
Requires: `confluent-hub install confluentinc/kafka-connect-jdbc:latest`

## Common Sink Connectors

1. **JDBC Sink** - Any SQL database (MySQL, PostgreSQL, SQL Server)
2. **Elasticsearch Sink** - Full-text search
3. **S3 Sink** - AWS object storage
4. **MongoDB Sink** - NoSQL database
5. **Cassandra Sink** - Wide-column store

## Monitoring Connectors

### Check running connectors
```bash
curl http://localhost:8083/connectors
```

### Check connector status
```bash
curl http://localhost:8083/connectors/file-sink/status
```

### List available connector plugins
```bash
curl http://localhost:8083/connector-plugins
```

## Real Database Example: PostgreSQL

```json
{
  "name": "postgres-sink",
  "config": {
    "connector.class": "io.confluent.connect.jdbc.JdbcSinkConnector",
    "tasks.max": "1",
    "topics": "application-logs",
    "connection.url": "jdbc:postgresql://localhost:5432/logs_db",
    "connection.user": "postgres",
    "connection.password": "password",
    "auto.create": "true",
    "insert.mode": "insert",
    "table.name.format": "application_logs"
  }
}
```

## Troubleshooting

### Check Connector Logs
Location: `C:\kafka\logs\connect.log`

### Common Issues
1. **Connector not starting**: Check configuration file syntax
2. **Permission errors**: Ensure output directory exists
3. **Connection errors**: Verify database is accessible

## Next Steps
1. Set up a real database (PostgreSQL/MySQL)
2. Install JDBC connector plugin
3. Stream data to multiple databases
4. Implement data transformations (SMT - Single Message Transforms)
5. Set up connector monitoring and alerting
