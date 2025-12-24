-- PostgreSQL Database Setup for Kafka Connect
-- Run this in your PostgreSQL database before starting the connector

-- Create database
CREATE DATABASE logs_database;

-- Connect to the database
\c logs_database

-- Create user for Kafka Connect
CREATE USER kafkauser WITH PASSWORD 'kafkapassword';
GRANT ALL PRIVILEGES ON DATABASE logs_database TO kafkauser;

-- Create logs table (or let Kafka Connect auto-create it)
CREATE TABLE IF NOT EXISTS application_logs (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP,
    level VARCHAR(20),
    message TEXT,
    service VARCHAR(100),
    request_id VARCHAR(50),
    ingestion_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Grant permissions
GRANT ALL PRIVILEGES ON TABLE application_logs TO kafkauser;
GRANT USAGE, SELECT ON SEQUENCE application_logs_id_seq TO kafkauser;

-- Create indexes for better query performance
CREATE INDEX idx_level ON application_logs(level);
CREATE INDEX idx_timestamp ON application_logs(timestamp);
CREATE INDEX idx_service ON application_logs(service);

-- Verify table
\d application_logs

-- Sample query to view logs after connector is running
-- SELECT * FROM application_logs ORDER BY timestamp DESC LIMIT 10;
