# Create Makefile
.PHONY: help install test run clean docker-up docker-down

help:
	@echo "TCGA/CPTAC Kafka Bioinformatics Pipeline"
	@echo ""
	@echo "Usage:"
	@echo "  make install      Install dependencies"
	@echo "  make test         Run tests"
	@echo "  make docker-up    Start Docker services"
	@echo "  make docker-down  Stop Docker services"
	@echo "  make run          Run pipeline"
	@echo "  make clean        Clean project"

install:
	pip install -r requirements.txt

test:
	pytest tests/ -v

docker-up:
	docker-compose up -d
	@echo "Services:"
	@echo "  Kafka UI: http://localhost:8080"
	@echo "  Jupyter: http://localhost:8888"

docker-down:
	docker-compose down -v

run:
	python run_pipeline.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf build/ dist/

