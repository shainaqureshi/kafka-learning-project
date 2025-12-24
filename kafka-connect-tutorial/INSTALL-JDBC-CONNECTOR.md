# Installing JDBC Connector for Kafka Connect

## The Issue
Base Kafka doesn't include the Confluent JDBC Sink connector needed for database integration.

## Solution: Download and Install Manually

### Step 1: Download the JDBC Connector
Visit: https://www.confluent.io/hub/confluentinc/kafka-connect-jdbc

Or download directly:
```powershell
# Create plugins directory
New-Item -ItemType Directory -Path "C:\kafka\plugins\kafka-connect-jdbc" -Force

# Download from browser (manual step):
# Go to: https://www.confluent.io/hub/confluentinc/kafka-connect-jdbc
# Click "Download" and extract the ZIP file
```

### Step 2: Extract to Plugins Directory
Extract the downloaded ZIP to: `C:\kafka\plugins\kafka-connect-jdbc\`

The structure should look like:
```
C:\kafka\plugins\kafka-connect-jdbc\
├── lib/
│   ├── kafka-connect-jdbc-10.7.4.jar
│   └── (other dependency JARs)
├── manifest.json
└── doc/
```

### Step 3: Copy SQLite JDBC Driver
```powershell
# Copy the SQLite JDBC driver to the connector's lib directory
Copy-Item "C:\kafka\libs\sqlite-jdbc.jar" -Destination "C:\kafka\plugins\kafka-connect-jdbc\lib\"
```

### Step 4: Update Kafka Connect Configuration
Edit `C:\kafka\config\connect-standalone.properties`:

Find the line:
```
plugin.path=
```

Change it to:
```
plugin.path=C:/kafka/plugins
```

### Step 5: Restart Kafka Connect
1. Stop the current Kafka Connect instance (close the PowerShell window or Ctrl+C)
2. Restart it:
```powershell
cd C:\kafka\bin\windows
.\connect-standalone.bat ..\..\config\connect-standalone.properties
```

### Step 6: Deploy the SQLite Connector
```powershell
$config = @'
{
  "name": "sqlite-logs-sink",
  "config": {
    "connector.class": "io.confluent.connect.jdbc.JdbcSinkConnector",
    "connection.url": "jdbc:sqlite:C:/sqlite/logs.db",
    "topics": "application-logs",
    "insert.mode": "insert",
    "table.name.format": "application_logs",
    "value.converter": "org.apache.kafka.connect.json.JsonConverter",
    "value.converter.schemas.enable": "false",
    "auto.create": "false",
    "auto.evolve": "false",
    "pk.mode": "none"
  }
}
'@

Invoke-RestMethod -Uri "http://localhost:8083/connectors" -Method POST -Body $config -ContentType "application/json"
```

### Step 7: Check Status
```powershell
Invoke-RestMethod -Uri "http://localhost:8083/connectors/sqlite-logs-sink/status" -Method GET | ConvertTo-Json -Depth 5
```

### Step 8: Verify Data in SQLite
```powershell
cd C:\sqlite
"SELECT * FROM application_logs ORDER BY id DESC LIMIT 10;" | .\sqlite3.exe -header -column "logs.db"
```

## Currently Working: File Sink Connector
Your Kafka Connect is currently working with the File Sink connector:
- Messages from `application-logs` topic are being written to: `C:\kafka\logs\application-logs-output.txt`
- This proves Kafka Connect is functional
- The JDBC connector just needs to be installed separately
