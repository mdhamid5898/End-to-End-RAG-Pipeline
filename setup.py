from setuptools import find_packages, setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="rag-pipeline-haystack",
    version="1.0.0",
    author="Hamid",
    author_email="mdhamid5898@gmail.com",
    description="End-to-End RAG Pipeline with Haystack and Pinecone",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/rag-pipeline-haystack",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.9",
    install_requires=[
        "pinecone-haystack>=1.0.0",
        "haystack-ai>=0.1.0",
        "fastapi>=0.104.0",
        "uvicorn>=0.24.0",
        "python-dotenv>=1.0.0",
        "sentence-transformers>=2.2.0",
        "pypdf>=3.17.0",
        "python-multipart>=0.0.6",
        "openai>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "rag-ingest=QASystem.ingestion:main",
            "rag-serve=app:main",
        ],
    },
)