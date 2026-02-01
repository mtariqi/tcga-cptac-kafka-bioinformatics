# Create setup documentation
# Setup Guide

## Prerequisites

1. **Docker & Docker Compose**
   ```bash
   # Install Docker
   curl -fsSL https://get.docker.com -o get-docker.sh
   sudo sh get-docker.sh
   
   # Install Docker Compose
   sudo apt-get install docker-compose

2. Python 3.9+
# Install Python
sudo apt-get install python3.9 python3-pip

3. Git
sudo apt-get install git

Installation

1. Clone the repository
git clone https://github.com/matriqi/tcga-cptac-kafka-bioinformatics.git
cd tcga-cptac-kafka-bioinformatics

2. Setup environment

# Copy environment variables
cp .env.example .env

# Edit if needed
nano .env

3. Start services

docker-compose up -d

4. Install Python packages

pip install -r requirements.txt

Quick Test

# Check if Kafka is running
docker-compose ps

# List Kafka topics
docker exec -it kafka kafka-topics --list --bootstrap-server localhost:9092

# Run a simple test
python -c "from kafka import KafkaProducer; print('Kafka connected!')"
