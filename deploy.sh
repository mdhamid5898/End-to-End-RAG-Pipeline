#!/bin/bash

# Production Deployment Script for RAG Pipeline
# This script sets up the RAG pipeline for production deployment

set -e  # Exit on any error

echo "Starting RAG Pipeline Production Deployment"

# Check if required tools are installed
command -v docker >/dev/null 2>&1 || { echo "Docker is required but not installed. Aborting." >&2; exit 1; }
command -v docker-compose >/dev/null 2>&1 || { echo "Docker Compose is required but not installed. Aborting." >&2; exit 1; }

# Check if .env file exists
if [ ! -f .env ]; then
    echo ".env file not found. Please copy .env.template to .env and configure your API keys."
    exit 1
fi

# Validate environment variables
source .env
if [ -z "$OPENAI_API_KEY" ] || [ -z "$PINECONE_API_KEY" ]; then
    echo "Required API keys not found in .env file."
    echo "Please ensure OPENAI_API_KEY and PINECONE_API_KEY are set."
    exit 1
fi

echo "Environment validation passed"

# Build and start services
echo "Building Docker containers..."
docker-compose build

echo "Starting services..."
docker-compose up -d

# Wait for services to be ready
echo "Waiting for services to start..."
sleep 10

# Health check
echo "🔍 Performing health check..."
if curl -f http://localhost:8000/health > /dev/null 2>&1; then
    echo "RAG Pipeline is running successfully!"
    echo "Access the application at: http://localhost:8000"
else
    echo "Health check failed. Check the logs:"
    docker-compose logs
    exit 1
fi

echo "Deployment Summary:"
echo "  - RAG API: http://localhost:8000"
echo "  - Redis Cache: localhost:6379"
echo "  - Logs: docker-compose logs -f"
echo "  - Stop: docker-compose down"

echo "Deployment completed successfully!"
