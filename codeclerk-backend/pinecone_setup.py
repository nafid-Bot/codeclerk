import os
from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def initialize_pinecone():
    """
    Initialize Pinecone and create index if it doesn't exist.
    """
    # Load Pinecone credentials
    PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
    INDEX_NAME = "wordpress-plugin-data"
    DIMENSION = 1536

    if not PINECONE_API_KEY:
        raise ValueError("Pinecone API key not set in .env!")

    # Initialize Pinecone
    pc = Pinecone(api_key=PINECONE_API_KEY)

    # Check if index exists
    if INDEX_NAME not in pc.list_indexes().names():
        print(f"Creating Pinecone index '{INDEX_NAME}' with dimension {DIMENSION}...")
        pc.create_index(
            name=INDEX_NAME,
            dimension=DIMENSION,
            metric="cosine",
            spec=ServerlessSpec(
                cloud='aws',
                region='us-west-2'
            )
        )
        print(f"Index '{INDEX_NAME}' created successfully.")
    else:
        print(f"Index '{INDEX_NAME}' already exists.")

    # Connect to the index
    index = pc.Index(INDEX_NAME)
    return index

def describe_index(index):
    """
    Describe the Pinecone index to verify its setup.
    """
    stats = index.describe_index_stats()
    print("Index Description:")
    print(stats)

if __name__ == "__main__":
    try:
        # Initialize Pinecone and connect to the index
        index = initialize_pinecone()
        
        # Describe the index
        describe_index(index)
    except Exception as e:
        print(f"Error during Pinecone setup: {e}")
