# Databases Compatible with Kafka Connect

Kafka Connect supports a wide variety of databases through connector plugins. Here's a comprehensive list:

## Relational Databases (SQL)

### 1. **MySQL**
- **Connector**: Confluent JDBC Sink/Source Connector
- **Use Case**: Most popular open-source relational database
- **CDC Support**: Yes (via Debezium)
- **Install**: `confluent-hub install confluentinc/kafka-connect-jdbc:latest`

### 2. **PostgreSQL**
- **Connector**: Confluent JDBC / Debezium PostgreSQL Connector
- **Use Case**: Advanced open-source database with JSON support
- **CDC Support**: Yes (via Debezium)
- **Install**: `confluent-hub install debezium/debezium-connector-postgresql:latest`

### 3. **Microsoft SQL Server**
- **Connector**: Confluent JDBC / Debezium SQL Server Connector
- **Use Case**: Enterprise Windows database
- **CDC Support**: Yes (via Debezium)
- **Install**: `confluent-hub install debezium/debezium-connector-sqlserver:latest`

### 4. **Oracle Database**
- **Connector**: Debezium Oracle Connector / Confluent JDBC
- **Use Case**: Enterprise-grade database
- **CDC Support**: Yes
- **Install**: `confluent-hub install debezium/debezium-connector-oracle:latest`

### 5. **IBM Db2**
- **Connector**: Debezium Db2 Connector
- **Use Case**: Mainframe and enterprise systems
- **CDC Support**: Yes
- **Install**: `confluent-hub install debezium/debezium-connector-db2:latest`

### 6. **MariaDB**
- **Connector**: JDBC Connector (MySQL compatible)
- **Use Case**: MySQL fork with additional features
- **CDC Support**: Yes (via Debezium MySQL connector)

### 7. **SQLite**
- **Connector**: JDBC Connector
- **Use Case**: Embedded database for local/edge applications
- **CDC Support**: Limited

## NoSQL Databases

### 8. **MongoDB**
- **Connector**: MongoDB Kafka Connector (official)
- **Use Case**: Document database for flexible schemas
- **CDC Support**: Yes (Change Streams)
- **Install**: `confluent-hub install mongodb/kafka-connect-mongodb:latest`

### 9. **Cassandra**
- **Connector**: DataStax Kafka Connector
- **Use Case**: Wide-column store for time-series data
- **CDC Support**: Yes
- **Install**: `confluent-hub install datastax/kafka-connect-cassandra-sink:latest`

### 10. **Apache HBase**
- **Connector**: HBase Sink Connector
- **Use Case**: Hadoop distributed database
- **CDC Support**: Limited

### 11. **Redis**
- **Connector**: Redis Sink Connector
- **Use Case**: In-memory cache and data store
- **CDC Support**: Yes
- **Install**: `confluent-hub install jcustenborder/kafka-connect-redis:latest`

### 12. **Couchbase**
- **Connector**: Couchbase Kafka Connector (official)
- **Use Case**: JSON document database with caching
- **CDC Support**: Yes
- **Install**: `confluent-hub install couchbase/kafka-connect-couchbase:latest`

### 13. **Neo4j**
- **Connector**: Neo4j Kafka Connector
- **Use Case**: Graph database for relationship-heavy data
- **CDC Support**: Yes
- **Install**: `confluent-hub install neo4j/kafka-connect-neo4j:latest`

## Cloud Databases

### 14. **Amazon RDS** (MySQL, PostgreSQL, SQL Server)
- **Connector**: JDBC Connector + Debezium
- **Use Case**: Managed AWS databases
- **CDC Support**: Yes

### 15. **Amazon Aurora** (MySQL/PostgreSQL compatible)
- **Connector**: JDBC Connector + Debezium
- **Use Case**: AWS cloud-native database
- **CDC Support**: Yes

### 16. **Amazon DynamoDB**
- **Connector**: DynamoDB Sink/Source Connector
- **Use Case**: AWS NoSQL key-value database
- **CDC Support**: Yes (Streams)
- **Install**: `confluent-hub install aws/aws-dynamodb-kafka-connect:latest`

### 17. **Azure SQL Database**
- **Connector**: JDBC Connector
- **Use Case**: Microsoft cloud database
- **CDC Support**: Yes

### 18. **Azure Cosmos DB**
- **Connector**: Cosmos DB Kafka Connector
- **Use Case**: Microsoft globally distributed database
- **CDC Support**: Yes
- **Install**: `confluent-hub install microsoft/kafka-connect-cosmosdb:latest`

### 19. **Google Cloud SQL** (MySQL, PostgreSQL)
- **Connector**: JDBC Connector + Debezium
- **Use Case**: GCP managed databases
- **CDC Support**: Yes

### 20. **Google BigQuery**
- **Connector**: BigQuery Sink Connector
- **Use Case**: GCP data warehouse
- **CDC Support**: Batch mode
- **Install**: `confluent-hub install wepay/kafka-connect-bigquery:latest`

### 21. **Snowflake**
- **Connector**: Snowflake Kafka Connector (official)
- **Use Case**: Cloud data warehouse
- **CDC Support**: Batch/streaming
- **Install**: `confluent-hub install snowflakeinc/snowflake-kafka-connector:latest`

## Time-Series Databases

### 22. **InfluxDB**
- **Connector**: InfluxDB Sink Connector
- **Use Case**: Time-series metrics and monitoring
- **CDC Support**: N/A
- **Install**: `confluent-hub install confluentinc/kafka-connect-influxdb:latest`

### 23. **TimescaleDB** (PostgreSQL extension)
- **Connector**: JDBC/PostgreSQL Connector
- **Use Case**: Time-series on PostgreSQL
- **CDC Support**: Yes

## Search and Analytics

### 24. **Elasticsearch**
- **Connector**: Elasticsearch Sink Connector
- **Use Case**: Full-text search and analytics
- **CDC Support**: N/A
- **Install**: `confluent-hub install confluentinc/kafka-connect-elasticsearch:latest`

### 25. **Apache Solr**
- **Connector**: Solr Sink Connector
- **Use Case**: Enterprise search platform
- **CDC Support**: N/A

## Data Warehouses

### 26. **Apache Hive**
- **Connector**: Hive Sink Connector
- **Use Case**: Hadoop data warehouse
- **CDC Support**: Batch mode

### 27. **Teradata**
- **Connector**: JDBC Connector
- **Use Case**: Enterprise data warehouse
- **CDC Support**: Limited

### 28. **Vertica**
- **Connector**: JDBC Connector
- **Use Case**: Analytics database
- **CDC Support**: Limited

## Key-Value Stores

### 29. **Memcached**
- **Connector**: Custom connectors available
- **Use Case**: Distributed memory caching
- **CDC Support**: N/A

### 30. **etcd**
- **Connector**: Custom connectors available
- **Use Case**: Distributed key-value store
- **CDC Support**: Yes

## Recommended Combinations

### For Enterprise:
- **SQL Server** + Kafka Connect JDBC
- **Oracle** + Debezium Oracle Connector
- **PostgreSQL** + Debezium PostgreSQL Connector

### For Cloud-Native:
- **Amazon Aurora** + Debezium
- **Snowflake** + Snowflake Connector
- **BigQuery** + BigQuery Connector

### For Real-Time Analytics:
- **PostgreSQL** (source) + **Elasticsearch** (sink)
- **MySQL** (source) + **InfluxDB** (sink)
- **MongoDB** (source) + **Neo4j** (sink)

### For Microservices:
- **MongoDB** (document store)
- **Redis** (caching)
- **PostgreSQL** (transactions)

## Installation Commands

### Generic JDBC Connector (works with most SQL databases):
```bash
confluent-hub install confluentinc/kafka-connect-jdbc:latest
```

### Debezium Connectors (CDC for databases):
```bash
# MySQL/MariaDB
confluent-hub install debezium/debezium-connector-mysql:latest

# PostgreSQL
confluent-hub install debezium/debezium-connector-postgresql:latest

# SQL Server
confluent-hub install debezium/debezium-connector-sqlserver:latest

# MongoDB
confluent-hub install debezium/debezium-connector-mongodb:latest
```

## Free & Easy to Start With

### Best for Learning:
1. **PostgreSQL** - Free, powerful, easy to install
2. **MySQL** - Very popular, lots of documentation
3. **MongoDB** - NoSQL, flexible schema
4. **SQLite** - No server needed, file-based

### Easiest Cloud Options:
1. **Supabase** (PostgreSQL) - Free tier
2. **MongoDB Atlas** - Free tier
3. **PlanetScale** (MySQL) - Free tier
4. **CockroachDB** - Free tier

## Which Should YOU Use?

### If you're learning:
→ Start with **PostgreSQL** or **MySQL** (free, well-documented)

### If you need flexibility:
→ Use **MongoDB** (schema-less)

### If you have high write volume:
→ Use **Cassandra** or **TimescaleDB**

### If you need real-time CDC:
→ Use **Debezium** with PostgreSQL/MySQL/SQL Server

### If you're in the cloud:
→ Match your cloud provider (AWS DynamoDB, Azure Cosmos DB, GCP BigQuery)
