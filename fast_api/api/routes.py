from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key or not api_key.startswith("sk-"):
    raise ValueError("❌ OPENAI_API_KEY is missing or invalid in .env")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

# Define APIRouter
router = APIRouter(prefix="/openai", tags=["OpenAI"])


