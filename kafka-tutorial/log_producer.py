"""
Kafka Producer: Simulates application logs
Sends log messages to Kafka topic 'application-logs'
"""

from kafka import KafkaProducer
import json
import time
import random
from datetime import datetime

# Kafka configuration
KAFKA_BROKER = 'localhost:9092'
TOPIC_NAME = 'application-logs'

# Log levels and sample messages
LOG_LEVELS = ['INFO', 'WARNING', 'ERROR', 'DEBUG']
LOG_MESSAGES = {
    'INFO': [
        'User logged in successfully',
        'Database connection established',
        'API request processed',
        'Cache updated',
        'Background job completed'
    ],
    'WARNING': [
        'High memory usage detected',
        'API response time exceeding threshold',
        'Retry attempt failed',
        'Disk space running low'
    ],
    'ERROR': [
        'Database connection failed',
        'Authentication failed',
        'File not found',
        'Null pointer exception',
        'Network timeout'
    ],
    'DEBUG': [
        'Function execution started',
        'Variable value changed',
        'Loop iteration completed',
        'Condition evaluated'
    ]
}

def create_log_message(log_level):
    """Generate a realistic log message"""
    message = random.choice(LOG_MESSAGES[log_level])
    
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'level': log_level,
        'message': message,
        'service': random.choice(['api-gateway', 'auth-service', 'database', 'cache']),
        'request_id': f'req-{random.randint(1000, 9999)}'
    }
    
    return log_entry

def main():
    # Create Kafka producer
    print(f"🚀 Starting Kafka Producer...")
    print(f"📡 Connecting to Kafka broker: {KAFKA_BROKER}")
    
    try:
        producer = KafkaProducer(
            bootstrap_servers=[KAFKA_BROKER],
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
        print(f"✅ Connected successfully!")
        print(f"📤 Sending logs to topic: {TOPIC_NAME}")
        print("-" * 60)
        
        # Generate and send logs
        message_count = 0
        while True:
            # Weighted random selection (more INFO, less ERROR)
            log_level = random.choices(
                LOG_LEVELS,
                weights=[60, 25, 10, 5],  # INFO > WARNING > ERROR > DEBUG
                k=1
            )[0]
            
            log_message = create_log_message(log_level)
            
            # Send to Kafka
            producer.send(TOPIC_NAME, value=log_message)
            message_count += 1
            
            # Display sent message
            emoji = {'INFO': 'ℹ️', 'WARNING': '⚠️', 'ERROR': '❌', 'DEBUG': '🔍'}
            print(f"{emoji.get(log_level, '📝')} [{message_count}] {log_level}: {log_message['message']}")
            
            # Random delay between messages (0.5 to 2 seconds)
            time.sleep(random.uniform(0.5, 2))
            
    except KeyboardInterrupt:
        print("\n\n⏹️  Producer stopped by user")
        print(f"📊 Total messages sent: {message_count}")
    except Exception as e:
        print(f"\n❌ Error: {e}")
    finally:
        if 'producer' in locals():
            producer.flush()
            producer.close()
            print("✅ Producer closed gracefully")

if __name__ == "__main__":
    print("\n" + "="*60)
    print("   KAFKA LOG PRODUCER - Real-Time Log Streaming")
    print("="*60 + "\n")
    main()
