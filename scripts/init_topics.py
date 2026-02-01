# Create initialization script
#!/usr/bin/env python3
"""Initialize Kafka topics for bioinformatics pipeline"""
import sys
sys.path.insert(0, '.')

from utils.kafka_helpers import KafkaManager

def main():
    """Create required topics"""
    kafka_manager = KafkaManager()
    
    topics = [
        ("tcga.clinical", 3),
        ("tcga.expression", 5),
        ("tcga.mutations", 5),
        ("cptac.proteomics", 3),
        ("cptac.phosphoproteomics", 3),
        ("breast_cancer.analysis", 3)
    ]
    
    print("Creating Kafka topics...")
    for topic_name, partitions in topics:
        success = kafka_manager.create_topic(topic_name, partitions=partitions)
        if success:
            print(f"✓ Created topic: {topic_name} ({partitions} partitions)")
        else:
            print(f"✗ Failed to create topic: {topic_name}")
    
    print("\nAll topics created successfully!")

if __name__ == "__main__":
    main()
