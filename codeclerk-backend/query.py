import os
from openai import OpenAI
from dotenv import load_dotenv
from file_search import search_plugin_file

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def retrieve_plugin_data(user_query, index):
    """
    Retrieve relevant plugin data using both vector search and file search.
    """
    # Vector search
    response = client.embeddings.create(
        input=user_query,
        model="text-embedding-ada-002"
    )
    query_embedding = response.data[0].embedding
    
    search_results = index.query(
        vector=query_embedding,
        top_k=3,
        include_metadata=True
    )
    
    vector_context = "\n".join(
        [match.metadata["text"] for match in search_results.matches]
    )
    
    # File search
    file_context = search_plugin_file(user_query)
    
    # Combine contexts with clear separation
    combined_context = f"""
    Vector Search Results:
    {vector_context}
    
    Direct File Search Results:
    {file_context}
    """
    
    return combined_context

def generate_gpt_response(user_query, context):
    """
    Generate a response using GPT with improved prompt.
    """
    prompt = f"""Based on the following WordPress plugin documentation from multiple sources, 
    provide a detailed and accurate answer to the user's question. 
    If different sources provide conflicting information, mention this in your response.
    If you cannot answer the question based on the provided context, say so.

    Context:
    {context}

    User Question: {user_query}
    
    Please structure your response with:
    1. Direct answer to the question
    2. Relevant code examples if available
    3. Additional context or considerations
    """

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a WordPress development expert who provides accurate, detailed answers based on official documentation and plugin source code."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.5,  # Reduced for more focused responses
        max_tokens=750    # Increased for more detailed responses
    )

    return response.choices[0].message.content
