# SQLite with Kafka Connect Tutorial

## What is SQLite?
SQLite is a file-based database - no server needed! Perfect for learning and local development.

## Download & Setup

### 1. Download SQLite Tools
Go to: https://www.sqlite.org/download.html
- Look for: **Precompiled Binaries for Windows**
- Download: `sqlite-tools-win-x64-*.zip` (~2 MB)

### 2. Extract and Setup
```powershell
# Create SQLite directory
New-Item -ItemType Directory -Path "C:\sqlite" -Force

# Extract downloaded zip to C:\sqlite
# You should have: C:\sqlite\sqlite3.exe
```

### 3. Test SQLite
```powershell
cd C:\sqlite
.\sqlite3.exe --version
```

## Quick Setup Script

Run this to download and setup automatically:

```powershell
# SQLite setup script
$sqliteDir = "C:\sqlite"
New-Item -ItemType Directory -Path $sqliteDir -Force

Write-Host "SQLite setup complete!" -ForegroundColor Green
Write-Host "Location: $sqliteDir" -ForegroundColor Cyan
Write-Host ""
Write-Host "Test with: cd C:\sqlite; .\sqlite3.exe --version" -ForegroundColor Yellow
```

## Create Your First Database

```powershell
cd C:\sqlite

# Create database and table
.\sqlite3.exe logs.db
```

Then in SQLite shell:
```sql
-- Create logs table
CREATE TABLE application_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    level TEXT,
    message TEXT,
    service TEXT,
    request_id TEXT,
    ingestion_timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Verify table
.schema application_logs

-- Exit
.quit
```

## Connect Kafka to SQLite

SQLite uses JDBC, so you'll need:
1. SQLite JDBC driver
2. JDBC Sink connector configuration

### Download SQLite JDBC Driver
- Go to: https://github.com/xerial/sqlite-jdbc/releases
- Download: `sqlite-jdbc-*.jar`
- Copy to: `C:\kafka\libs\sqlite-jdbc.jar`

### Kafka Connect Configuration

File: `connect-sqlite-sink.properties`
```properties
name=sqlite-logs-sink
connector.class=io.confluent.connect.jdbc.JdbcSinkConnector
tasks.max=1

# Kafka topic
topics=application-logs

# SQLite connection
connection.url=jdbc:sqlite:C:/sqlite/logs.db
connection.user=
connection.password=

# Table settings
auto.create=true
auto.evolve=true
insert.mode=insert
table.name.format=application_logs

# Converters
key.converter=org.apache.kafka.connect.storage.StringConverter
value.converter=org.apache.kafka.connect.json.JsonConverter
value.converter.schemas.enable=false
```

## SQLite Commands Quick Reference

### Open Database
```powershell
cd C:\sqlite
.\sqlite3.exe logs.db
```

### Useful SQLite Commands
```sql
-- List all tables
.tables

-- Show table structure
.schema application_logs

-- View data
SELECT * FROM application_logs LIMIT 10;

-- Count records
SELECT COUNT(*) FROM application_logs;

-- Count by log level
SELECT level, COUNT(*) as count 
FROM application_logs 
GROUP BY level 
ORDER BY count DESC;

-- Recent errors
SELECT * FROM application_logs 
WHERE level = 'ERROR' 
ORDER BY timestamp DESC 
LIMIT 5;

-- Search messages
SELECT * FROM application_logs 
WHERE message LIKE '%database%' 
LIMIT 10;

-- Export to CSV
.mode csv
.output logs_export.csv
SELECT * FROM application_logs;
.output stdout

-- Exit
.quit
```

## Advantages of SQLite

✅ No installation required
✅ No admin rights needed
✅ Single file database
✅ Perfect for learning
✅ Easy to backup (just copy .db file)
✅ No server to manage
✅ Fast for small to medium datasets
✅ ACID compliant
✅ Portable across platforms

## Limitations

⚠️ Not ideal for high concurrency
⚠️ Single writer at a time
⚠️ Not designed for large-scale production
⚠️ Limited to local file system

## File Locations

- **SQLite executable**: `C:\sqlite\sqlite3.exe`
- **Database file**: `C:\sqlite\logs.db`
- **JDBC driver**: `C:\kafka\libs\sqlite-jdbc.jar`

## Next Steps

1. Download SQLite tools
2. Create database and table
3. Test with sample data
4. Connect Kafka Connect to SQLite
5. Stream Kafka messages to database
