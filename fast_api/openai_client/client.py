from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from api import routes
from dotenv import load_dotenv

router = routes.router
client = routes.client

# Request/Response Schemas
class PromptRequest(BaseModel):
    prompt: str

class PromptResponse(BaseModel):
    reply: str

# Endpoint
@router.post("/generate", response_model=PromptResponse)
async def generate_text(request: PromptRequest):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": request.prompt}],
            max_tokens=200
        )

        reply = response.choices[0].message.content
        return {"reply": reply}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))