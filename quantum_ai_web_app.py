import sys
import os
import uvicorn

if __name__ == "__main__":
    # Ensure current directory is in system path to resolve module imports
    current_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.append(current_dir)
    
    print("⚛️ Starting Quantum AI Chatbot Server...")
    print("🚀 API Documentation available at: http://localhost:5000/docs")
    print("🌐 Frontend dev server runs on port 5173 via Vite (npm run dev)")
    
    # Run FastAPI app
    uvicorn.run("backend.main:app", host="0.0.0.0", port=5000, reload=True)
