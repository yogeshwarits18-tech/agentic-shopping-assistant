from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.database import init_db
from app.agent import ask_agent
from app.tools import search_products, compare_products, check_inventory, retrieve_product_knowledge

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="Agentic Shopping Assistant",
    description="A learning project demonstrating tool-using shopping assistance.",
    version="1.0.0",
    lifespan=lifespan
)

class ChatRequest(BaseModel):
    message: str = Field(min_length=3, max_length=1000)

class SearchRequest(BaseModel):
    query: str = ""
    max_price: int | None = Field(default=None, ge=0)
    category: str = ""

@app.get("/")
def home():
    return {"message":"Agentic Shopping Assistant API is running.", "docs":"/docs"}

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/chat")
def chat(request: ChatRequest):
    return ask_agent(request.message)

@app.post("/products/search")
def product_search(request: SearchRequest):
    return {"products":search_products(request.query, request.max_price, request.category)}

@app.get("/products/{product_id}/inventory")
def inventory(product_id: str):
    result = check_inventory(product_id)
    if "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])
    return result

@app.post("/products/compare")
def compare(product_ids: list[str]):
    if not product_ids or len(product_ids) > 5:
        raise HTTPException(status_code=400, detail="Provide between 1 and 5 product IDs.")
    return {"products":compare_products(product_ids)}

@app.get("/knowledge")
def knowledge(question: str):
    return {"results":retrieve_product_knowledge(question)}
