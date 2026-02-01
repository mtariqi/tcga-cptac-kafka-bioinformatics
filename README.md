# TCGA/CPTAC Breast Cancer Analysis with Apache Kafka

![Kafka Bioinformatics](https://img.shields.io/badge/Bioinformatics-Kafka-blue)
![Python](https://img.shields.io/badge/Python-3.9%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

A scalable, real-time bioinformatics pipeline for TCGA and CPTAC breast cancer data analysis using Apache Kafka.

## 📋 Overview

This project implements a distributed streaming pipeline for multi-omics breast cancer data analysis, integrating:
- **TCGA** (The Cancer Genome Atlas) genomic data
- **CPTAC** (Clinical Proteomic Tumor Analysis Consortium) proteomics data
- **Real-time processing** with Apache Kafka
- **Multi-omics integration** for comprehensive cancer analysis

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.9+
- 8GB+ RAM (16GB recommended)

### Installation

```bash
# Clone repository
git clone https://github.com/matriqi/tcga-cptac-kafka-bioinformatics.git
cd tcga-cptac-kafka-bioinformatics

# Setup environment
cp .env.example .env
docker-compose up -d

# Install Python dependencies
pip install -r requirements.txt

# Initialize Kafka topics
python scripts/init_topics.py

# Run the pipeline
python run_pipeline.py

## Architecture

```
<img width="1322" height="938" alt="image" src="https://github.com/user-attachments/assets/13d11c57-c4b7-454c-aac1-7cf8262cbe99" />

```
📊 Data Pipeline
1. Data Ingestion
TCGA-BRCA: RNA-seq, DNA-seq, clinical data

CPTAC-BRCA: Proteomics, phosphoproteomics, clinical

Real-time streaming from sequencing instruments

2. Processing Steps
Clinical Data Processing - Patient metadata normalization

Genomic Alignment - Real-time sequence alignment

Variant Calling - Stream-based mutation detection

Proteomics Integration - Multi-omics correlation

Quality Control - Automated QC metrics

3. Analysis Modules
Subtype Classification (PAM50, TNM staging)

Survival Analysis (Cox regression)

Differential Expression (DESeq2 streaming)

Pathway Analysis (Reactome, KEGG)

🔧 Configuration
Environment Variables

# Kafka Configuration
KAFKA_BROKERS=localhost:9092
KAFKA_SCHEMA_REGISTRY=http://localhost:8081

# TCGA API
GDC_API_TOKEN=your_token
TCGA_PROJECTS=TCGA-BRCA

# CPTAC
CPTAC_VERSION=2.0
CPTAC_DATA_DIR=./data/cptac

# Database
POSTGRES_DB=genomics
POSTGRES_USER=research
Kafka Topics
Topic	        | Partitions |	Description
tcga.clinical	| 3	         |  Patient clinical data
tcga.expression|	5	      |  RNA-seq expression
tcga.mutations|	5	     |     Somatic mutations
cptac.proteomics|	3  |	Mass spec proteomics
breast_cancer.analysis |	3  |	Analysis results

Usage Examples
1. Stream TCGA Data
from producers.tcga_downloader import TCGADownloader

downloader = TCGADownloader()
downloader.stream_project("TCGA-BRCA", 
                         data_types=["clinical", "expression"])

2. Real-time Analysis

from consumers.variant_analyzer import VariantAnalyzer

analyzer = VariantAnalyzer()
analyzer.subscribe_to_topics(["tcga.mutations", "cptac.proteomics"])
analyzer.run_analysis()

3. Jupyter Integration
# In Jupyter notebook
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer('breast_cancer.analysis',
                        bootstrap_servers='localhost:9092')
for msg in consumer:
    data = json.loads(msg.value)
    # Interactive analysis

Testing
# Run unit tests
pytest tests/ -v

# Integration tests
python -m pytest tests/test_integration.py

# Load testing
python tests/load_test.py --messages 10000
📊 Monitoring
Access monitoring dashboards:

Kafka UI: http://localhost:8080

Grafana: http://localhost:3000 (admin/admin)

Jupyter: http://localhost:8888

MinIO: http://localhost:9001

🎯 Research Applications
1. Real-time Subtype Discovery
PAM50 classification streaming

New subtype detection

Treatment response prediction

2. Biomarker Identification
Multi-omics biomarker discovery

Real-time validation

Clinical correlation

3. Clinical Trial Matching
Patient-data streaming

Eligibility checking

Trial matching algorithms

4. Drug Response Prediction
Molecular signature analysis

Drug target identification

Personalized therapy suggestions

📚 Publications & References
This pipeline enables research in:

Nature Communications-style multi-omics integration

Cell Systems real-time analytics

Bioinformatics streaming algorithms

JCO Clinical Cancer Informatics clinical applications

## Contributing
Fork the repository

Create feature branch (git checkout -b feature/amazing)

Commit changes (git commit -m 'Add amazing feature')

Push to branch (git push origin feature/amazing)

Open Pull Request

## 📄 License
MIT License - see LICENSE file

## Acknowledgments
TCGA Research Network for genomic data

CPTAC Consortium for proteomics data

Apache Kafka community

Bioinformatics open-source tools

📞 Support
Issues: GitHub Issues

Discussions: GitHub Discussions

Email: tariqul@scired.com



