"""
Kafka Consumer: Processes application logs
Reads log messages from Kafka topic and analyzes them
"""

from kafka import KafkaConsumer
import json
from datetime import datetime
from collections import defaultdict

# Kafka configuration
KAFKA_BROKER = 'localhost:9092'
TOPIC_NAME = 'application-logs'
GROUP_ID = 'log-processor-group'

class LogProcessor:
    def __init__(self):
        self.stats = defaultdict(int)
        self.error_logs = []
        self.start_time = datetime.now()
        
    def process_log(self, log_entry):
        """Process individual log message"""
        level = log_entry.get('level', 'UNKNOWN')
        message = log_entry.get('message', '')
        service = log_entry.get('service', 'unknown')
        
        # Update statistics
        self.stats[f'{level}_count'] += 1
        self.stats['total_messages'] += 1
        
        # Track errors for alerting
        if level == 'ERROR':
            self.error_logs.append(log_entry)
            if len(self.error_logs) > 5:
                self.error_logs.pop(0)  # Keep only last 5 errors
        
        return level, message, service
    
    def display_stats(self):
        """Display current statistics"""
        elapsed = (datetime.now() - self.start_time).total_seconds()
        rate = self.stats['total_messages'] / elapsed if elapsed > 0 else 0
        
        print("\n" + "="*60)
        print("📊 REAL-TIME STATISTICS")
        print("="*60)
        print(f"Total Messages: {self.stats['total_messages']}")
        print(f"Message Rate: {rate:.2f} msgs/sec")
        print("-"*60)
        print(f"ℹ️  INFO:    {self.stats.get('INFO_count', 0)}")
        print(f"⚠️  WARNING: {self.stats.get('WARNING_count', 0)}")
        print(f"❌ ERROR:   {self.stats.get('ERROR_count', 0)}")
        print(f"🔍 DEBUG:   {self.stats.get('DEBUG_count', 0)}")
        
        if self.error_logs:
            print("\n🚨 RECENT ERRORS:")
            for err in self.error_logs[-3:]:
                print(f"  • [{err['timestamp']}] {err['message']} (Service: {err['service']})")
        
        print("="*60 + "\n")

def main():
    print("\n" + "="*60)
    print("   KAFKA LOG CONSUMER - Real-Time Log Analysis")
    print("="*60 + "\n")
    
    print(f"🚀 Starting Kafka Consumer...")
    print(f"📡 Connecting to Kafka broker: {KAFKA_BROKER}")
    
    try:
        # Create Kafka consumer
        consumer = KafkaConsumer(
            TOPIC_NAME,
            bootstrap_servers=[KAFKA_BROKER],
            group_id=GROUP_ID,
            auto_offset_reset='earliest',  # Start from beginning if no offset
            enable_auto_commit=True,
            value_deserializer=lambda m: json.loads(m.decode('utf-8'))
        )
        
        print(f"✅ Connected successfully!")
        print(f"📥 Consuming logs from topic: {TOPIC_NAME}")
        print(f"👥 Consumer group: {GROUP_ID}")
        print("-"*60)
        print("Press Ctrl+C to stop and view final statistics\n")
        
        processor = LogProcessor()
        message_count = 0
        
        # Consume messages
        for message in consumer:
            log_entry = message.value
            level, msg, service = processor.process_log(log_entry)
            message_count += 1
            
            # Display message
            emoji = {'INFO': 'ℹ️', 'WARNING': '⚠️', 'ERROR': '❌', 'DEBUG': '🔍'}
            print(f"{emoji.get(level, '📝')} [{message_count}] [{service}] {msg}")
            
            # Show stats every 10 messages
            if message_count % 10 == 0:
                processor.display_stats()
                
    except KeyboardInterrupt:
        print("\n\n⏹️  Consumer stopped by user")
        if 'processor' in locals():
            processor.display_stats()
        print("\n✅ Consumer closed gracefully")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
