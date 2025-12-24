@echo off
echo ========================================
echo  Kafka Tutorial Setup
echo ========================================
echo.

echo [1/3] Installing Python dependencies...
pip install -r requirements.txt
echo.

echo [2/3] Creating Kafka topic 'application-logs'...
cd C:\kafka
.\bin\windows\kafka-topics.bat --create --topic application-logs --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1 --if-not-exists
echo.

echo [3/3] Verifying topic creation...
.\bin\windows\kafka-topics.bat --list --bootstrap-server localhost:9092
echo.

echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Terminal 1: python log_producer.py
echo 2. Terminal 2: python log_consumer.py
echo.
pause
