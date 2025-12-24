# Kafka Connect REST API Examples

When running Kafka Connect in distributed mode, you can manage connectors via REST API.

## Prerequisites
- Kafka Connect running in distributed mode on `http://localhost:8083`

## Common REST API Commands

### 1. List All Connectors
```bash
curl http://localhost:8083/connectors
```

### 2. Get Connector Status
```bash
curl http://localhost:8083/connectors/mysql-logs-sink/status
```

### 3. Create New Connector
```bash
curl -X POST http://localhost:8083/connectors -H "Content-Type: application/json" -d @connect-jdbc-sink-example.json
```

### 4. Update Connector Configuration
```bash
curl -X PUT http://localhost:8083/connectors/mysql-logs-sink/config -H "Content-Type: application/json" -d '{
  "connector.class": "io.confluent.connect.jdbc.JdbcSinkConnector",
  "tasks.max": "2",
  "topics": "application-logs"
}'
```

### 5. Pause Connector
```bash
curl -X PUT http://localhost:8083/connectors/mysql-logs-sink/pause
```

### 6. Resume Connector
```bash
curl -X PUT http://localhost:8083/connectors/mysql-logs-sink/resume
```

### 7. Restart Connector
```bash
curl -X POST http://localhost:8083/connectors/mysql-logs-sink/restart
```

### 8. Delete Connector
```bash
curl -X DELETE http://localhost:8083/connectors/mysql-logs-sink
```

### 9. List Available Connector Plugins
```bash
curl http://localhost:8083/connector-plugins
```

### 10. Validate Connector Configuration
```bash
curl -X PUT http://localhost:8083/connector-plugins/JdbcSinkConnector/config/validate -H "Content-Type: application/json" -d '{
  "connector.class": "io.confluent.connect.jdbc.JdbcSinkConnector",
  "connection.url": "jdbc:mysql://localhost:3306/logs_database"
}'
```

## PowerShell Examples (Windows)

### List Connectors
```powershell
Invoke-RestMethod -Uri "http://localhost:8083/connectors" -Method Get
```

### Create Connector
```powershell
$config = Get-Content connect-jdbc-sink-example.json | ConvertFrom-Json
Invoke-RestMethod -Uri "http://localhost:8083/connectors" -Method Post -Body ($config | ConvertTo-Json -Depth 10) -ContentType "application/json"
```

### Get Connector Status
```powershell
Invoke-RestMethod -Uri "http://localhost:8083/connectors/mysql-logs-sink/status" -Method Get | ConvertTo-Json
```

### Delete Connector
```powershell
Invoke-RestMethod -Uri "http://localhost:8083/connectors/mysql-logs-sink" -Method Delete
```

## Monitoring Script

Save as `monitor-connectors.ps1`:

```powershell
# Monitor all Kafka connectors
while ($true) {
    Clear-Host
    Write-Host "=== Kafka Connect Status ===" -ForegroundColor Cyan
    Write-Host ""
    
    $connectors = Invoke-RestMethod -Uri "http://localhost:8083/connectors" -Method Get
    
    foreach ($conn in $connectors) {
        $status = Invoke-RestMethod -Uri "http://localhost:8083/connectors/$conn/status" -Method Get
        
        $color = if ($status.connector.state -eq "RUNNING") { "Green" } else { "Red" }
        Write-Host "Connector: $conn" -ForegroundColor White
        Write-Host "  State: $($status.connector.state)" -ForegroundColor $color
        Write-Host "  Tasks: $($status.tasks.Count)" -ForegroundColor White
        Write-Host ""
    }
    
    Start-Sleep -Seconds 5
}
```

## Response Examples

### Successful Connector Creation
```json
{
  "name": "mysql-logs-sink",
  "config": {
    "connector.class": "io.confluent.connect.jdbc.JdbcSinkConnector",
    "tasks.max": "1",
    "topics": "application-logs"
  },
  "tasks": [],
  "type": "sink"
}
```

### Connector Status
```json
{
  "name": "mysql-logs-sink",
  "connector": {
    "state": "RUNNING",
    "worker_id": "localhost:8083"
  },
  "tasks": [
    {
      "id": 0,
      "state": "RUNNING",
      "worker_id": "localhost:8083"
    }
  ],
  "type": "sink"
}
```
