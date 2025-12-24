@echo off
echo ========================================
echo  Kafka Connect - File Sink Example
echo ========================================
echo.

echo Creating output directory...
mkdir "C:\Users\squreshi5\OneDrive - GREEN DOT CORPORATION\Documents\GitHub\Data Governance\kafka-connect-tutorial\output" 2>nul
echo.

echo Starting Kafka Connect in standalone mode...
echo Output will be written to: output\application-logs.txt
echo.
echo Press Ctrl+C to stop
echo ========================================
echo.

cd C:\kafka
.\bin\windows\connect-standalone.bat ^
  .\config\connect-standalone.properties ^
  "%~dp0connect-file-sink.properties"

pause
