from haystack import Pipeline
from haystack.components.writers import DocumentWriter
from haystack.components.preprocessors import DocumentSplitter
from haystack.components.embedders import SentenceTransformersDocumentEmbedder
from haystack_integrations.document_stores.pinecone import PineconeDocumentStore
from haystack.components.converters import PyPDFToDocument
from pathlib import Path
import os
from dotenv import load_dotenv
from QASystem.utils import pinecone_config

def ingest(document_store):
    indexing = Pipeline()

    # ading the components in pipleine
    indexing.add_component("converter", PyPDFToDocument())
    indexing.add_component("splitter", DocumentSplitter(split_length=500, split_overlap=100))
    indexing.add_component("embedder", SentenceTransformersDocumentEmbedder(model="sentence-transformers/all-mpnet-base-v2"))
    indexing.add_component("writer", DocumentWriter(document_store))

    indexing.connect("converter", "splitter")
    indexing.connect("splitter", "embedder")
    indexing.connect("embedder", "writer")

    indexing.run(
        {"converter": {
            "sources": [Path("/Users/apple/Documents/LLMs/Sunny/End to end rag pipeline/data/2005.11401v4.pdf")]
        }}
    )


if __name__ == "__main__":
    document_Store = pinecone_config()
    ingest(document_Store)
