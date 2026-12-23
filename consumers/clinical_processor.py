# ==============================================================================
# Project     : tcga-cptac-kafka-bioinformatics
# File        : consumers/clinical_processor.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

from kafka import KafkaConsumer, KafkaProducer
import json
import logging

logger = logging.getLogger(__name__)

class ClinicalDataProcessor:
    def __init__(self, bootstrap_servers='localhost:9092'):
        self.consumer = KafkaConsumer(
            'tcga.clinical',
            bootstrap_servers=bootstrap_servers,
            group_id='clinical_processors',
            value_deserializer=lambda x: json.loads(x.decode('utf-8'))
        )
        
        self.producer = KafkaProducer(
            bootstrap_servers=bootstrap_servers,
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
    
    def process_message(self, message):
        """Process clinical data message"""
        source = message.get('source', 'TCGA')
        logger.info(f"Processing clinical data from {source}")
        
        # Send to analysis topic
        self.producer.send('breast_cancer.analysis', {
            'data_type': 'clinical',
            'source': source,
            'status': 'processed'
        })
    
    def run(self):
        """Start processing"""
        logger.info("Starting clinical data processor...")
        for message in self.consumer:
            self.process_message(message.value)

if __name__ == "__main__":
    processor = ClinicalDataProcessor()
    processor.run()

