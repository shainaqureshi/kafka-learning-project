-- MySQL Database Setup for Kafka Connect
-- Run this in your MySQL database before starting the connector

-- Create database
CREATE DATABASE IF NOT EXISTS logs_database;
USE logs_database;

-- Create user for Kafka Connect
CREATE USER IF NOT EXISTS 'kafkauser'@'localhost' IDENTIFIED BY 'kafkapassword';
GRANT ALL PRIVILEGES ON logs_database.* TO 'kafkauser'@'localhost';
FLUSH PRIVILEGES;

-- Create logs table (or let Kafka Connect auto-create it)
CREATE TABLE IF NOT EXISTS application_logs (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME,
    level VARCHAR(20),
    message TEXT,
    service VARCHAR(100),
    request_id VARCHAR(50),
    ingestion_timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_level (level),
    INDEX idx_timestamp (timestamp),
    INDEX idx_service (service)
);

-- Verify table
DESCRIBE application_logs;

-- Sample query to view logs after connector is running
-- SELECT * FROM application_logs ORDER BY timestamp DESC LIMIT 10;
