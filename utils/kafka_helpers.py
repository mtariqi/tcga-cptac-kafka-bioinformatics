# ==============================================================================
# Project     : tcga-cptac-kafka-bioinformatics
# File        : utils/kafka_helpers.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

"""Kafka helper functions for bioinformatics pipeline"""
from kafka.admin import KafkaAdminClient, NewTopic
from kafka.errors import TopicAlreadyExistsError
import logging

logger = logging.getLogger(__name__)

class KafkaManager:
    def __init__(self, bootstrap_servers='localhost:9092'):
        self.bootstrap_servers = bootstrap_servers
        self.admin_client = KafkaAdminClient(
            bootstrap_servers=bootstrap_servers,
            client_id='bioinformatics-pipeline'
        )
    
    def create_topic(self, name, partitions=1, replication_factor=1):
        """Create a Kafka topic"""
        topic = NewTopic(
            name=name,
            num_partitions=partitions,
            replication_factor=replication_factor
        )
        
        try:
            self.admin_client.create_topics([topic])
            logger.info(f"Created topic: {name}")
            return True
        except TopicAlreadyExistsError:
            logger.info(f"Topic already exists: {name}")
            return False
        except Exception as e:
            logger.error(f"Error creating topic {name}: {str(e)}")
            return False
    
    def list_topics(self):
        """List all topics"""
        return self.admin_client.list_topics()

