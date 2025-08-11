from haystack.utils import Secret
from haystack.components.embedders import SentenceTransformersTextEmbedder
from haystack.components.builders import PromptBuilder
from haystack_integrations.components.retrievers.pinecone import PineconeEmbeddingRetriever
from haystack.components.generators import OpenAIGenerator
from haystack import Pipeline
from QASystem.ingestion import ingest
from QASystem.utils import pinecone_config
import os
from dotenv import load_dotenv


prompt_template = """Answer the following question using ONLY the information provided in the documents below. Do not use any external knowledge.
                     If the documents do not contain enough information to answer the question, reply with 'I don't know'.
                     
                     Question: {{query}}
                     
                     Documents:
                     {% for doc in documents %}
                        {{ doc.content }}
                     {% endfor %}
                     
                     Answer: 
                  """
 
HF_TOKEN = os.getenv("OPENAI_API_KEY")
os.environ['OPENAI_API_KEY'] = HF_TOKEN 

def get_result(query):                  
    # Create components individually first
    text_embedder = SentenceTransformersTextEmbedder(model="sentence-transformers/all-mpnet-base-v2")
    text_embedder.warm_up()
    
    retriever = PineconeEmbeddingRetriever(
        document_store=pinecone_config(),
        top_k=10  # Retrieve more documents
    )
    
    prompt_builder = PromptBuilder(template=prompt_template)
    
    llm = OpenAIGenerator(model="gpt-3.5-turbo", api_key=Secret.from_env_var("OPENAI_API_KEY"))
    
    # Create the pipeline and add components
    query_pipeline = Pipeline()
    query_pipeline.add_component("text_embedder", text_embedder)
    query_pipeline.add_component("retriever", retriever)
    query_pipeline.add_component("prompt_builder", prompt_builder)
    query_pipeline.add_component("llm", llm)

    query_pipeline.connect("text_embedder.embedding", "retriever.query_embedding")
    query_pipeline.connect("retriever.documents", "prompt_builder.documents")
    query_pipeline.connect("prompt_builder", "llm")

    # Add debugging statements to check if documents are being retrieved
    print(f"Querying with: {query}")
    
    
    # First, generate embedding for query
    embedding = text_embedder.run(text=query)["embedding"]
    

    
    # Now run the retrieval and prompt building part of the pipeline manually
    embedding_results = {"embedding": embedding}
    retrieval_results = retriever.run(query_embedding=embedding_results["embedding"])
    
    # Use the retrieved documents for the prompt builder
    prompt_results = prompt_builder.run(documents=retrieval_results["documents"], query=query)
    
    # Pass to LLM
    results = llm.run(prompt=prompt_results["prompt"])
    
    # Format results to match pipeline output structure
    results = {
        "retriever": retrieval_results,
        "llm": results
    }
    
    # Print retrieved documents to see if any are returned
    if 'retriever' in results and 'documents' in results['retriever']:
        print(f"Number of documents retrieved: {len(results['retriever']['documents'])}")
    else:
        print("No documents were retrieved from Pinecone")

    return results['llm']['replies'][0]

if __name__ == '__main__':
    # Loading the environment variable
    load_dotenv()
    PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
    os.environ['PINECONE_API_KEY'] = PINECONE_API_KEY
    
    print("Environment variables loaded.")
    
    # Check if we need to ingest documents first
    from QASystem.utils import pinecone_config
    from QASystem.ingestion import ingest
    
    # Uncomment the next line to ingest documents if not already ingested
    # ingest(pinecone_config())
    
    # Try different formulations of the query
    print("\n--- Testing with specific query ---")
    result = get_result("What is Retrieval-Augmented Generation (RAG) and how does it work?")
    print("Final answer:", result)