@echo off
echo ========================================
echo  SQLite Setup for Kafka Connect
echo ========================================
echo.

set SQLITE_DIR=C:\sqlite
set SQLITE_DB=%SQLITE_DIR%\logs.db

REM Create SQLite directory
if not exist "%SQLITE_DIR%" (
    mkdir "%SQLITE_DIR%"
    echo Created directory: %SQLITE_DIR%
)

REM Check if SQLite is downloaded
if not exist "%SQLITE_DIR%\sqlite3.exe" (
    echo.
    echo ERROR: sqlite3.exe not found!
    echo.
    echo Please download SQLite from:
    echo https://www.sqlite.org/download.html
    echo.
    echo Look for: sqlite-tools-win-x64-*.zip
    echo Extract to: %SQLITE_DIR%
    echo.
    pause
    exit /b 1
)

echo.
echo SQLite found: %SQLITE_DIR%\sqlite3.exe
echo.

REM Create database and table if not exists
echo Creating database and table...
echo.

"%SQLITE_DIR%\sqlite3.exe" "%SQLITE_DB%" ^
"CREATE TABLE IF NOT EXISTS application_logs ( ^
    id INTEGER PRIMARY KEY AUTOINCREMENT, ^
    timestamp TEXT, ^
    level TEXT, ^
    message TEXT, ^
    service TEXT, ^
    request_id TEXT, ^
    ingestion_timestamp DATETIME DEFAULT CURRENT_TIMESTAMP ^
); ^
SELECT 'Table created/verified: application_logs';"

echo.
echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo Database location: %SQLITE_DB%
echo.
echo To view data:
echo   cd %SQLITE_DIR%
echo   sqlite3.exe logs.db
echo   SELECT * FROM application_logs;
echo.
pause
