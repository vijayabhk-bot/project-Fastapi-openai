from fastapi import FastAPI
from api import routes
from openai_client import client

# Create FastAPI app
app = FastAPI(title="FastAPI + OpenAI with Router")

# Include router
app.include_router(routes.router)

@app.get("/")
def root():
    return {"message": "FastAPI OpenAI app is running!"}
