# PostgreSQL Portable Setup (No Admin Rights Required)

## Download PostgreSQL Binaries

1. Go to: https://www.enterprisedb.com/download-postgresql-binaries
2. Select: **PostgreSQL 16.x** (or 15.x)
3. Select: **Windows x86-64**
4. Download the ZIP file (not the installer)

## Installation Steps (No Admin Rights)

### 1. Extract Files
```powershell
# Extract to your user directory
Expand-Archive -Path "postgresql-16.*.zip" -DestinationPath "C:\Users\squreshi5\postgres-portable"
```

### 2. Initialize Database
```powershell
cd "C:\Users\squreshi5\postgres-portable\pgsql\bin"

# Initialize data directory
.\initdb.exe -D "C:\Users\squreshi5\postgres-portable\data" -U postgres -W
# When prompted, set password (e.g., "postgres")
```

### 3. Start PostgreSQL
```powershell
# Start PostgreSQL server
.\pg_ctl.exe -D "C:\Users\squreshi5\postgres-portable\data" -l logfile start
```

### 4. Verify Installation
```powershell
# Connect to database
.\psql.exe -U postgres
```

## Quick Setup Script

Save as `setup-postgres-portable.ps1`:

```powershell
$pgDir = "C:\Users\squreshi5\postgres-portable"
$pgBin = "$pgDir\pgsql\bin"
$pgData = "$pgDir\data"

Write-Host "Setting up PostgreSQL Portable..." -ForegroundColor Cyan

# Initialize if not done
if (-not (Test-Path $pgData)) {
    Write-Host "Initializing database..." -ForegroundColor Yellow
    & "$pgBin\initdb.exe" -D $pgData -U postgres
}

# Start PostgreSQL
Write-Host "Starting PostgreSQL..." -ForegroundColor Green
& "$pgBin\pg_ctl.exe" -D $pgData -l "$pgDir\logfile.log" start

# Wait a moment
Start-Sleep -Seconds 2

Write-Host ""
Write-Host "✅ PostgreSQL is running!" -ForegroundColor Green
Write-Host "Connection: localhost:5432" -ForegroundColor Cyan
Write-Host "Username: postgres" -ForegroundColor Cyan
Write-Host ""
Write-Host "To connect: cd $pgBin; .\psql.exe -U postgres" -ForegroundColor Yellow
```

## Stop PostgreSQL
```powershell
cd "C:\Users\squreshi5\postgres-portable\pgsql\bin"
.\pg_ctl.exe -D "C:\Users\squreshi5\postgres-portable\data" stop
```

## Connect from Kafka

Connection String:
```
jdbc:postgresql://localhost:5432/postgres
Username: postgres
Password: (your password)
```

## Advantages
✅ No admin rights required
✅ Full PostgreSQL features
✅ Can run anywhere
✅ Easy to backup (just copy data folder)
✅ Multiple versions can coexist
