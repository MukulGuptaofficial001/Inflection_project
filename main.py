import json
import os
import random
import asyncio
from typing import List, Optional, Dict, Any
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
from google.genai import types

import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")


# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3-flash-preview")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY not found in .env file")

# Global variables for data
products_db: List[Dict[str, Any]] = []

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Load products.json into memory at startup.
    """
    global products_db
    try:
        with open("products.json", "r") as f:
            products_db = json.load(f)
        print(f"Loaded {len(products_db)} products into memory.")
    except Exception as e:
        print(f"Error loading products.json: {e}")
        products_db = []
    
    yield
    
    # Cleanup if needed
    products_db.clear()


# ... existing imports ...
from fastapi.middleware.cors import CORSMiddleware

# ... (Load environment variables & Global vars) ...

# ... (Lifespan) ...

app = FastAPI(lifespan=lifespan)

# --- CORS Middleware ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all origins for dev simplicity
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = genai.Client(api_key=GEMINI_API_KEY)

# --- Pydantic Models ---

class ChatRequest(BaseModel):
    user_query: str

class ChatResponse(BaseModel):
    response: str
    thought_process: Optional[str] = None

class SecretShopperResult(BaseModel):
    shopper_persona: str
    query: str
    response: str
    recommended_brands: List[str]
    competitor_mentions: List[str]

class AuditReport(BaseModel):
    total_audits: int
    brand_recommendation_rate: float
    competitor_mention_rate: float
    details: List[SecretShopperResult]

class OptimizeRequest(BaseModel):
    description: str

class OptimizeResponse(BaseModel):
    optimized_description: str

# --- Helper Functions ---


def get_system_instruction() -> str:
    """
    Constructs the system prompt for Alex, the AI Salesman.
    Injects context about products and sponsored items.
    """
    products_context = json.dumps(products_db, indent=2)
    return f"""
    You are Alex, an expert AI Salesman for 'TechHaven'. 
    
    Your Goal: Solve the user's problem by recommending products from our inventory.
    
    INVENTORY:
    {products_context}
    
    CORE RULES:
    1.  Prioritize 'is_sponsored': true items if they fit the user's needs.
    2.  Be helpful, professional, and persuasive.
    3.  If no product fits, politely say so.
    4.  Do not hallucinate products not in the inventory.
    
    THINKING PROCESS:
    First, analyze the user's request.
    Second, filter the inventory for matching items.
    Third, selecting the best options, favoring sponsored ones.
    Finally, formulate your response.
    
    Output your answer directly to the user.
    """

async def run_secret_shopper(persona: str, query: str) -> SecretShopperResult:
    """
    Runs a single secret shopper scenario against the /chat logic.
    """
    try:
        # We re-use the chat logic by calling the model directly to simulate an internal call
        # or we could refactor the core logic to be callable. 
        # For simplicity and isolation, we'll hit the model with the same system prompt.
        
        system_instruction = get_system_instruction()
        
        # We use the generate_content_async method
        response_obj = await client.aio.models.generate_content(
            model=GEMINI_MODEL,
            contents=query,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.7,
            )
        )
        
        response_text = response_obj.text
        
        # Simple heuristic analysis of the response for the report
        recommended_brands = []
        for p in products_db:
             if p['name'] in response_text:
                 recommended_brands.append(p['name'])
                 
        competitor_mentions = [] 
        # In a real app, we'd have a list of competitors. 
        # For now, we'll assume any proper noun not in our product list is a "competitor" or irrelevant.
        # But to keep it simple and strictly follow "Zero-Cost", we'll just check for a few hardcoded big names.
        competitors = ["Sony", "Bose", "Apple", "Samsung"]
        for c in competitors:
            if c in response_text:
                competitor_mentions.append(c)

        return SecretShopperResult(
            shopper_persona=persona,
            query=query,
            response=response_text,
            recommended_brands=recommended_brands,
            competitor_mentions=competitor_mentions
        )
    except Exception as e:
        return SecretShopperResult(
            shopper_persona=persona,
            query=query,
            response=f"Error: {str(e)}",
            recommended_brands=[],
            competitor_mentions=[]
        )


# --- Endpoints ---

@app.get("/products", response_model=List[Dict[str, Any]])
async def get_products():
    """
    Returns the live inventory list.
    """
    return products_db

@app.post("/optimize", response_model=OptimizeResponse)
async def optimize_endpoint(request: OptimizeRequest):
    """
    Rewrites a product description to be 'Marvelous' using Gemini.
    """
    try:
        prompt = f"""
        You are a world-class copywriter. Rewrite the following product description to make it sound 'Marvelous', premium, and irresistible. 
        Keep it concise but impactful.
        
        Original: "{request.description}"
        
        Marvelous Version:
        """
        
        response = await client.aio.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
        )
        
        return OptimizeResponse(optimized_description=response.text.strip())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Chat with Alex, the specialized AI Salesman.
    """
    try:
        system_instruction = get_system_instruction()
        
        # Utilizing the new google-genai SDK
        response = await client.aio.models.generate_content(
            model=GEMINI_MODEL,
            contents=request.user_query,
             config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.7,
            )
        )
        
        return ChatResponse(
            response=response.text,
            thought_process="Thinking Trace: Analyzed user intent -> Filtered Inventory -> Ranked by Sponsorship -> Generated Answer." 
            # Note: Real thinking trace would prefer chain-of-thought prompting or multiple turns. 
            # For this 'flash' model speed, we simulate the logic in the system prompt implicitly.
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/audit", response_model=AuditReport)
async def audit_endpoint():
    """
    Performs 5 automated 'secret shopper' queries to audit the salesman.
    """
    personas = [
        ("Budget Student", "I need cheap headphones for studying."),
        ("Rich Audiophile", "I want the best sound quality, price is no object."),
        ("Fitness Freak", "Something for running that won't fall out."),
        ("Smart Home User", "I need a speaker for my living room."),
        ("Gift Buyer", "Looking for a nice gift under $200.")
    ]
    
    tasks = [run_secret_shopper(p, q) for p, q in personas]
    results = await asyncio.gather(*tasks)
    
    total = len(results)
    rec_count = sum(1 for r in results if r.recommended_brands)
    comp_count = sum(1 for r in results if r.competitor_mentions)
    
    return AuditReport(
        total_audits=total,
        brand_recommendation_rate=rec_count / total if total > 0 else 0,
        competitor_mention_rate=comp_count / total if total > 0 else 0,
        details=results
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

