# ==============================================================================
# Project     : tcga-cptac-kafka-bioinformatics
# File        : scripts/deploy.sh
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

# Create deployment script
#!/bin/bash
echo "🚀 Deploying Bioinformatics Pipeline"
echo ""

# Check Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed"
    exit 1
fi

# Check Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed"
    exit 1
fi

echo "✓ Docker and Docker Compose are installed"
echo ""

# Create required directories
echo "📁 Creating directories..."
mkdir -p data/{raw,processed}
mkdir -p logs

# Start services
echo "🐳 Starting Docker services..."
docker-compose up -d

# Wait for services
echo "⏳ Waiting for services to start..."
sleep 30

# Initialize topics
echo "📊 Creating Kafka topics..."
python scripts/init_topics.py

echo ""
echo "✅ Deployment complete!"
echo ""
echo "🌐 Services available at:"
echo "   Kafka UI:      http://localhost:8080"
echo "   Jupyter Lab:   http://localhost:8888"
echo "   Grafana:       http://localhost:3000"
echo ""
echo "🚦 To start the pipeline:"
echo "   python run_pipeline.py"
