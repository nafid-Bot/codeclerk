import os
import json
from openai import OpenAI
from pinecone_setup import initialize_pinecone
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Initialize Pinecone
index = initialize_pinecone()

# Function to generate embeddings and upload to Pinecone
def upload_plugin_data_to_pinecone(plugin_data, index):
    """
    Embed and upload plugin data to Pinecone.
    :param plugin_data: List of dictionaries with 'id' and 'text' keys.
    :param index: Pinecone index object.
    """
    for entry in plugin_data:
        # Generate embedding for each plugin entry
        response = client.embeddings.create(
            input=entry["text"],
            model="text-embedding-ada-002"
        )
        embedding = response.data[0].embedding
        
        # Upload the embedding to Pinecone
        index.upsert([(entry["id"], embedding, {"text": entry["text"]})])
        print(f"Uploaded entry ID {entry['id']} to Pinecone.")

if __name__ == "__main__":
    # Load the hooks data from plugin_parse.py
    with open('plugin_parse.py', 'r') as f:
        content = f.read()
        # Convert the content to a Python dictionary
        parsed_data = eval(content)
    
    # Get the hooks data
    hooks_data = parsed_data.get('hooks', [])
    
    # Upload to Pinecone
    upload_plugin_data_to_pinecone(hooks_data, index)
    print(f"Uploaded {len(hooks_data)} hooks to Pinecone.")
