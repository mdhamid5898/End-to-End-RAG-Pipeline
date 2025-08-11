# Docker Deployment Guide

This guide explains how to deploy the RAG Pipeline using Docker and Docker Compose.

## Prerequisites

- Docker (version 20.0 or higher)
- Docker Compose (version 2.0 or higher)
- Your API keys (OpenAI and Pinecone) configured in `.env` file

## Quick Start

### 1. Environment Setup

```bash
# Copy environment template
cp .env.template .env

# Edit with your API keys
nano .env  # or use your preferred editor
```

Your `.env` file should contain:
```env
OPENAI_API_KEY=your_openai_api_key_here
PINECONE_API_KEY=your_pinecone_api_key_here
```

### 2. Deploy with Docker Compose (Recommended)

```bash
# Build and start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### 3. Deploy with Single Docker Container

```bash
# Build the image
docker build -t rag-pipeline:latest .

# Run the container
docker run -d \
  --name rag-app \
  -p 8000:8000 \
  --env-file .env \
  -v $(pwd)/data:/app/data \
  rag-pipeline:latest

# View logs
docker logs -f rag-app

# Stop container
docker stop rag-app
docker rm rag-app
```

## Services Overview

### RAG Application
- **Port**: 8000
- **Health Check**: http://localhost:8000/health
- **Web Interface**: http://localhost:8000

### Redis Cache (Optional)
- **Port**: 6379
- **Purpose**: Caching for improved performance
- **Data Persistence**: Enabled with volume mounting

## Docker Compose Services

```yaml
services:
  rag-app:       # Main RAG application
  redis:         # Cache layer (optional but recommended)
```

## Volume Mounting

The Docker setup includes volume mounting for:
- **Data Directory**: `./data:/app/data` - For PDF documents
- **Environment File**: `./.env:/app/.env` - For API keys
- **Redis Data**: `redis_data:/data` - For cache persistence

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for GPT models | Yes |
| `PINECONE_API_KEY` | Pinecone API key for vector database | Yes |
| `PYTHONPATH` | Python path (set automatically) | No |
| `PYTHONUNBUFFERED` | Python output buffering (set automatically) | No |

## Health Checks

The Docker container includes built-in health checks:
- **Interval**: 30 seconds
- **Timeout**: 30 seconds
- **Retries**: 3
- **Endpoint**: `http://localhost:8000/health`

## Production Deployment

### Using the Deployment Script

```bash
# Make script executable
chmod +x deploy.sh

# Run deployment
./deploy.sh
```

### Manual Production Deployment

1. **Set production environment variables**:
   ```bash
   export OPENAI_API_KEY="your_production_key"
   export PINECONE_API_KEY="your_production_key"
   ```

2. **Deploy with production settings**:
   ```bash
   docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
   ```

3. **Monitor the deployment**:
   ```bash
   docker-compose logs -f
   ```

## Makefile Commands

For convenience, you can use the provided Makefile:

```bash
# Build Docker image
make docker-build

# Run Docker container
make docker-run

# Deploy with Docker Compose
make deploy
```

## Troubleshooting

### Common Issues

1. **Port already in use**:
   ```bash
   # Check what's using port 8000
   lsof -i :8000
   
   # Use different port
   docker run -p 8080:8000 rag-pipeline:latest
   ```

2. **Permission issues with volumes**:
   ```bash
   # Ensure proper permissions
   chmod 755 data/
   sudo chown -R $USER:$USER data/
   ```

3. **API key not found**:
   ```bash
   # Verify .env file exists and has correct format
   cat .env
   
   # Check container environment
   docker exec rag-app env | grep API_KEY
   ```

4. **Health check failing**:
   ```bash
   # Check application logs
   docker logs rag-app
   
   # Test health endpoint manually
   curl http://localhost:8000/health
   ```

### Debugging Commands

```bash
# Enter container shell
docker exec -it rag-app /bin/bash

# Check container resources
docker stats rag-app

# Inspect container configuration
docker inspect rag-app

# View detailed logs
docker logs --details rag-app
```

## Performance Tuning

### Memory and CPU Limits

Add resource limits to `docker-compose.yml`:

```yaml
services:
  rag-app:
    deploy:
      resources:
        limits:
          memory: 2G
          cpus: '1.0'
        reservations:
          memory: 1G
          cpus: '0.5'
```

### Redis Configuration

For production, consider configuring Redis with:

```yaml
redis:
  command: redis-server --maxmemory 256mb --maxmemory-policy allkeys-lru
```

## Security Considerations

1. **API Keys**: Never commit `.env` files to version control
2. **Network**: Use Docker networks for service communication
3. **Volumes**: Limit volume mounts to necessary directories only
4. **User**: Run containers with non-root users when possible

## Monitoring

### Health Checks

```bash
# Container health status
docker ps --format "table {{.Names}}\t{{.Status}}"

# Application health endpoint
curl http://localhost:8000/health
```

### Metrics Collection

Consider adding monitoring services:
- Prometheus for metrics
- Grafana for visualization
- ELK stack for logging

## Scaling

### Horizontal Scaling

```yaml
services:
  rag-app:
    deploy:
      replicas: 3
    ports:
      - "8000-8002:8000"
```

### Load Balancing

Use nginx or a cloud load balancer for multiple instances.

## Backup and Recovery

### Data Backup

```bash
# Backup Redis data
docker run --rm -v rag_redis_data:/data -v $(pwd):/backup alpine tar czf /backup/redis-backup.tar.gz /data

# Backup application data
tar czf app-data-backup.tar.gz data/
```

### Recovery

```bash
# Restore Redis data
docker run --rm -v rag_redis_data:/data -v $(pwd):/backup alpine tar xzf /backup/redis-backup.tar.gz -C /

# Restore application data
tar xzf app-data-backup.tar.gz
```

---

For more information, see the main README.md or open an issue on GitHub.
