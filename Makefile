.PHONY: help install test lint format clean build run deploy docker-build docker-run

# Default target
help:
	@echo "Available commands:"
	@echo "  install     - Install dependencies"
	@echo "  test        - Run tests"
	@echo "  lint        - Run linting"
	@echo "  format      - Format code"
	@echo "  clean       - Clean build artifacts"
	@echo "  build       - Build the package"
	@echo "  run         - Run the application"
	@echo "  deploy      - Deploy with Docker Compose"
	@echo "  docker-build - Build Docker image"
	@echo "  docker-run  - Run Docker container"
	@echo "  ingest      - Run document ingestion"

# Install dependencies
install:
	pip install -r requirement.txt
	pip install -e ".[dev]"

# Run tests
test:
	pytest -v

# Run linting
lint:
	flake8 QASystem/ app.py
	black --check QASystem/ app.py

# Format code
format:
	black QASystem/ app.py
	isort QASystem/ app.py

# Clean build artifacts
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf __pycache__/
	find . -name "*.pyc" -delete
	find . -name "*.pyo" -delete

# Build the package
build: clean
	python setup.py sdist bdist_wheel

# Run the application
run:
	python app.py

# Run document ingestion
ingest:
	python -m QASystem.ingestion

# Deploy with Docker Compose
deploy:
	./deploy.sh

# Build Docker image
docker-build:
	docker build -t rag-pipeline:latest .

# Run Docker container
docker-run: docker-build
	docker run -p 8000:8000 --env-file .env rag-pipeline:latest

# Development setup
dev-setup: install
	cp .env.template .env
	@echo "Please edit .env with your API keys"

# Full CI pipeline
ci: lint test build
