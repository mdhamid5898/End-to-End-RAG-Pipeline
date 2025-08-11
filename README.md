# End-to-End RAG Pipeline with Haystack and Pinecone

A complete Retrieval-Augmented Generation (RAG) system built with Haystack framework, Pinecone vector database, and FastAPI for serving the application.

## Overview

This project implements a full-stack RAG pipeline that:
- Ingests PDF documents and splits them into chunks
- Generates embeddings using SentenceTransformers
- Stores embeddings in Pinecone vector database
- Retrieves relevant documents based on user queries
- Generates contextual answers using OpenAI GPT models
- Serves the application through a FastAPI web interface

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   PDF Document  │───▶│   Preprocessing  │───▶│   Embeddings    │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                                        │
                                                        ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│  User Interface │◀───│     FastAPI      │◀───│   Pinecone DB   │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                │                       ▲
                                ▼                       │
                       ┌──────────────────┐    ┌─────────────────┐
                       │   OpenAI GPT     │◀───│   Retriever     │
                       └──────────────────┘    └─────────────────┘
```

## Features

- **Document Ingestion**: PDF parsing and intelligent chunking
- **Vector Storage**: Efficient embedding storage with Pinecone
- **Semantic Search**: Dense retrieval using sentence transformers
- **Answer Generation**: Context-aware responses using OpenAI GPT
- **Web Interface**: Clean FastAPI-based web application
- **Modular Design**: Separate components for ingestion, retrieval, and generation

## Project Structure

```
End to end rag pipeline/
├── QASystem/                 # Core RAG system package
│   ├── __init__.py
│   ├── ingestion.py          # Document processing and embedding
│   ├── retrievalandgeneration.py  # Query processing and answer generation
│   └── utils.py              # Pinecone configuration utilities
├── templates/                # Web interface templates
│   └── index.html            # FastAPI web interface template
├── data/                     # Document storage
│   └── 2005.11401v4.pdf      # Sample RAG research paper
├── tests/                    # Test suite
│   ├── __init__.py
│   ├── test_ingestion.py     # Ingestion pipeline tests
│   ├── test_retrieval.py     # Retrieval and generation tests
│   └── test_app.py           # FastAPI application tests
├── docs/                     # Documentation
│   ├── ARCHITECTURE.md       # Detailed architecture documentation
│   ├── API.md                # API reference
│   └── DEPLOYMENT.md         # Deployment guide
├── .github/                  # GitHub workflows
│   └── workflows/
│       └── ci.yml            # Continuous integration pipeline
├── app.py                    # FastAPI web application
├── requirement.txt           # Python dependencies
├── setup.py                  # Package setup configuration
├── Makefile                  # Development automation
├── Dockerfile                # Docker container configuration
├── docker-compose.yml        # Multi-service Docker setup
├── deploy.sh                 # Deployment script
├── pytest.ini               # Test configuration
├── .env.template             # Environment variables template
├── .gitignore                # Git ignore rules
├── LICENSE                   # MIT license
├── CONTRIBUTING.md           # Contribution guidelines
└── README.md                 # This file
```

## Installation

### Prerequisites

- Python 3.9+
- OpenAI API key
- Pinecone API key
- Docker (optional, for containerized deployment)

### Option 1: Quick Setup with Makefile

```bash
# Clone the repository
git clone <repository-url>
cd "End to end rag pipeline"

# Setup development environment (installs dependencies and creates .env template)
make dev-setup

# Edit .env file with your API keys
# OPENAI_API_KEY=your_openai_api_key_here
# PINECONE_API_KEY=your_pinecone_api_key_here
```

### Option 2: Manual Setup

#### 1. Clone the Repository

```bash
git clone <repository-url>
cd "End to end rag pipeline"
```

#### 2. Create Virtual Environment

```bash
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
```

#### 3. Install Dependencies

```bash
# Install all dependencies
make install
# or manually:
pip install -r requirement.txt
pip install -e ".[dev]"
```

#### 4. Environment Setup

Create a `.env` file from template:

```bash
cp .env.template .env
```

Edit `.env` with your API keys:

```env
OPENAI_API_KEY=your_openai_api_key_here
PINECONE_API_KEY=your_pinecone_api_key_here
```

## 🔧 Configuration

### Pinecone Setup

1. Create a Pinecone account at [pinecone.io](https://pinecone.io)
2. Create a new index with the following specifications:
   - **Index Name**: `default`
   - **Namespace**: `default`
   - **Dimensions**: `768`
   - **Metric**: `cosine`

### OpenAI Setup

1. Get your API key from [OpenAI Platform](https://platform.openai.com)
2. Add it to your `.env` file

## Usage

### Quick Start with Makefile

```bash
# Ingest documents
make ingest

# Run the web application
make run

# Run tests
make test

# Format and lint code
make format
make lint

# Build and deploy with Docker
make docker-build
make docker-run
```

### Manual Usage

#### 1. Document Ingestion

First, ingest your documents into the vector database:

```bash
python -m QASystem.ingestion
# or using Makefile:
make ingest
```

This will:
- Parse the PDF document in the `data/` directory
- Split it into 500-word chunks with 100-word overlap
- Generate embeddings using `sentence-transformers/all-mpnet-base-v2`
- Store embeddings in Pinecone

#### 2. Test Retrieval and Generation

Test the RAG pipeline directly:

```bash
python -m QASystem.retrievalandgeneration
```

#### 3. Run Web Application

Start the FastAPI server:

```bash
python app.py
# or using Makefile:
make run
```

## Deployment

### Option 1: Docker Deployment (Recommended)

```bash
# Build and run with Docker Compose
make deploy

# Or manually:
docker-compose up --build
```

### Option 2: Production Deployment

```bash
# Use the deployment script
./deploy.sh

# Or manually build and run Docker
make docker-build
make docker-run
```

The application will be available at `http://localhost:8000`

## Development

### Running Tests

```bash
# Run all tests
make test

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_ingestion.py
```

### Code Quality

```bash
# Format code
make format

# Run linting
make lint

# Run full CI pipeline (lint + test + build)
make ci
```

### Project Management

```bash
# See all available commands
make help

# Clean build artifacts
make clean

# Build package
make build
```

## How It Works

### Document Processing Pipeline

1. **PDF Parsing**: Uses PyPDF to extract text from PDF documents
2. **Text Chunking**: Splits documents into overlapping chunks for better context preservation
3. **Embedding Generation**: Creates dense vector representations using SentenceTransformers
4. **Vector Storage**: Stores embeddings in Pinecone for fast similarity search

### Query Processing Pipeline

1. **Query Embedding**: Converts user question to vector representation
2. **Similarity Search**: Retrieves top-k most relevant document chunks
3. **Context Assembly**: Combines retrieved documents into a coherent context
4. **Answer Generation**: Uses OpenAI GPT to generate contextual answers
5. **Response Formatting**: Returns structured response to the user

## Example Usage

**Query**: "What is Retrieval-Augmented Generation (RAG) and how does it work?"

**Response**: RAG (Retrieval-Augmented Generation) is a model that combines a retriever with a generator to improve performance on knowledge-intensive NLP tasks. The retriever component retrieves relevant documents based on the input query, while the generator uses this retrieved information to generate the target sequence...

## Testing

The project includes comprehensive testing infrastructure:

### Test Structure

- `tests/test_ingestion.py` - Document processing and embedding tests
- `tests/test_retrieval.py` - Retrieval and generation pipeline tests  
- `tests/test_app.py` - FastAPI application tests

### Running Tests

```bash
# Run all tests
make test

# Run with coverage
pytest --cov=QASystem

# Run specific test categories
pytest tests/test_ingestion.py -v
pytest tests/test_retrieval.py -v
pytest tests/test_app.py -v
```

### Test Features

- Document retrieval verification
- Embedding quality checks
- Pipeline component testing
- End-to-end workflow validation
- API endpoint testing

## 🔧 Customization

### Adding New Documents

1. Place PDF files in the `data/` directory
2. Update the file path in `QASystem/ingestion.py`
3. Run the ingestion script

### Modifying Chunk Size

Edit the `DocumentSplitter` parameters in `ingestion.py`:

```python
DocumentSplitter(split_length=500, split_overlap=100)
```

### Changing Embedding Model

Update the model in both `ingestion.py` and `retrievalandgeneration.py`:

```python
SentenceTransformersDocumentEmbedder(model="sentence-transformers/all-mpnet-base-v2")
```

### Adjusting Retrieval Parameters

Modify the retrieval settings in `retrievalandgeneration.py`:

```python
PineconeEmbeddingRetriever(document_store=pinecone_config(), top_k=10)
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## References

- [Haystack Documentation](https://docs.haystack.deepset.ai/)
- [Pinecone Documentation](https://docs.pinecone.io/)
- [RAG Paper](https://arxiv.org/abs/2005.11401) - The research paper used as sample data
- [SentenceTransformers](https://www.sbert.net/)

## Troubleshooting

### Common Issues

1. **"No documents retrieved from Pinecone"**
   - Ensure documents are properly ingested
   - Check Pinecone API key and index configuration
   - Verify embedding model consistency between ingestion and retrieval

2. **OpenAI API Errors**
   - Verify API key is correctly set in `.env`
   - Check API quota and billing status

3. **Memory Issues**
   - Reduce chunk size or batch size for large documents
   - Use CPU for FAISS operations to save GPU memory

## Support

For questions or issues, please open an issue on GitHub or contact the maintainers.

---

Built with using Haystack, Pinecone, and FastAPI
