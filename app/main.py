"""FastAPI main application with agent endpoint."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from loguru import logger

from agents.supervisor_agent import supervisor_agent
from memory.conversation_memory import conversation_memory


# Initialize FastAPI app
app = FastAPI(
    title="Agent Usecase 2",
    description="AI-powered agent with account, facility, and notes management",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic models for request/response
class UserRequest(BaseModel):
    """Request model for agent endpoint."""
    text: str
    user_id: str
    title: str
    account_id: str


class AgentResponse(BaseModel):
    """Response model for agent endpoint."""
    conversation_id: str
    final_response: str
    card_key: str
    account_overview: List[dict] = []
    rewards_overview: Optional[dict] = None
    facility_overview: Optional[List[dict]] = None
    order_overview: Optional[dict] = None
    note_overview: List[dict] = []


@app.on_event("startup")
async def startup_event():
    """Initialize application on startup."""
    logger.info("FastAPI application starting up")
    logger.info("Agent and memory modules loaded")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on application shutdown."""
    logger.info("FastAPI application shutting down")


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Agent Usecase 2 API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/agent", response_model=AgentResponse)
async def agent_endpoint(request: UserRequest):
    """Main agent endpoint for processing user requests.
    
    Args:
        request: UserRequest containing text, user_id, title, and account_id
        
    Returns:
        AgentResponse matching strict response schema
    """
    try:
        logger.info(
            f"Received request - user_id: {request.user_id}, "
            f"account_id: {request.account_id}"
        )
        
        # Fetch conversation history
        history = conversation_memory.get_conversation_history(
            user_id=request.user_id,
            account_id=request.account_id,
            limit=10
        )
        
        # Process request with agent
        response = supervisor_agent.process(
            user_input=request.text,
            conversation_history=history,
            user_id=request.user_id,
            account_id=request.account_id
        )
        
        # Store conversation in memory
        conversation_memory.add_message(
            user_id=request.user_id,
            text=request.text,
            response=response["final_response"],
            account_id=request.account_id,
            card_key=response["card_key"]
        )
        
        logger.success(f"Successfully processed request for user_id: {request.user_id}")
        return response
        
    except Exception as e:
        logger.error(f"Error processing agent request: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/conversation/{user_id}")
async def get_conversation(user_id: str):
    """Get conversation history for a user.
    
    Args:
        user_id: The unique identifier for the user
        
    Returns:
        Conversation history for the user
    """
    try:
        history = conversation_memory.get_conversation_history(
            user_id=user_id,
            limit=50
        )
        
        logger.info(f"Retrieved conversation history for user_id: {user_id}")
        return {
            "user_id": user_id,
            "conversations": history,
            "count": len(history)
        }
        
    except Exception as e:
        logger.error(f"Error retrieving conversation history: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/conversation/{user_id}")
async def clear_conversation(user_id: str):
    """Clear conversation history for a user.
    
    Args:
        user_id: The unique identifier for the user
        
    Returns:
        Success message
    """
    try:
        success = conversation_memory.clear_history(user_id)
        
        if success:
            logger.info(f"Cleared conversation history for user_id: {user_id}")
            return {"message": f"Conversation history cleared for user_id: {user_id}"}
        else:
            raise HTTPException(
                status_code=404,
                detail=f"No conversation history found for user_id: {user_id}"
            )
            
    except Exception as e:
        logger.error(f"Error clearing conversation history: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

