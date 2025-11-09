from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pinecone_setup import initialize_pinecone
from query import retrieve_plugin_data, generate_gpt_response
from dotenv import load_dotenv
import traceback

# Load environment variables (API keys)
load_dotenv()

# Initialize FastAPI app
app = FastAPI(title="WordPress Plugin RAG API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Pinecone index
try:
    index = initialize_pinecone()
except Exception as e:
    print(f"Error initializing Pinecone: {str(e)}")
    index = None

# Define a Pydantic model for the input
class QueryRequest(BaseModel):
    user_query: str  # The user's query (e.g., "How do I use add_action in WordPress?")

@app.post("/plugin-query")
async def plugin_query(request: QueryRequest):
    """
    API endpoint to handle plugin-related queries.
    :param request: The user query as input.
    :return: A GPT-generated answer based on retrieved context.
    """
    try:
        if not index:
            raise HTTPException(status_code=500, detail="Pinecone index not initialized")

        # Get combined context
        context = retrieve_plugin_data(request.user_query, index)
        
        if not context or not context.strip():
            return {
                "answer": "No relevant documentation found for your query.",
                "context": ""
            }
        
        # Generate response
        gpt_response = generate_gpt_response(request.user_query, context)
        
        # Return both response and context
        return {
            "answer": gpt_response,
            "context": context  # Now includes both vector and file search results
        }
    except Exception as e:
        # Get the full error traceback
        error_traceback = traceback.format_exc()
        print(f"Error in plugin_query: {str(e)}")
        print(f"Traceback: {error_traceback}")
        # Handle errors gracefully
        raise HTTPException(
            status_code=500, 
            detail=f"An error occurred: {str(e)}\nTraceback: {error_traceback}"
        )

# Add a health check endpoint
@app.get("/health")
async def health_check():
    """
    Health check endpoint to verify the API is running
    """
    return {"status": "healthy", "pinecone_initialized": index is not None}
