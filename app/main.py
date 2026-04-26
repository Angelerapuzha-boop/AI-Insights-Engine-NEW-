from fastapi import FastAPI
from app.api.routes import router

# Updated version to v2.0 
app = FastAPI(title="Title Generator AI Backend", version="v2.0")

app.include_router(router, prefix="/v1")

@app.get("/health")
def health_check():
    """Health check endpoint for Kubernetes/CI/CD"""
    return {"status": "healthy"}