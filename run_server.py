"""Run the FastAPI server with Uvicorn."""
import uvicorn

if __name__ == '__main__':
    uvicorn.run("airbnb_agent.api:app", host="127.0.0.1", port=8000, log_level="info")
