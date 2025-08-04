"""
Main entry point for the research system
"""
import os
import uvicorn
from dotenv import load_dotenv
from research_system.api import create_app

# Load environment variables from .env file
load_dotenv()


def run_api_server(host: str = "0.0.0.0", port: int = 8003, reload: bool = False):
    """
    Run the FastAPI server
    
    Args:
        host: Host to bind to
        port: Port to bind to  
        reload: Whether to enable auto-reload
    """
    if reload:
        # Use import string for reload mode
        uvicorn.run(
            "research_system.api.endpoints:create_app", 
            host=host, 
            port=port, 
            reload=True,
            factory=True
        )
    else:
        # Use app instance for non-reload mode
        app = create_app()
        uvicorn.run(app, host=host, port=port, reload=False)




if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "api":
        print("Starting FastAPI server...")
        run_api_server(reload=True)
    else:
        print("Starting FastAPI server...")
        run_api_server(reload=True)