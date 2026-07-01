from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from db.database import engine
from db import models

# Create tables on startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Malayalam Bus Bot API")

# Allow frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def root():
    return {"status": "Malayalam Bus Bot running"}

@app.post("/chat")
def chat(request: ChatRequest):
    # Phase 1: text input only
    # Will be replaced by /voice endpoint in Phase 2
    from nlp.intent_extractor import extract_intent_slots
    from booking.schedule_lookup import lookup_buses
    from nlp.prompts import generate_response

    intent, slots = extract_intent_slots(request.message)
    db_results = lookup_buses(intent, slots)
    reply = generate_response(request.message, intent, slots, db_results)

    return {
        "intent": intent,
        "slots": slots,
        "results": db_results,
        "reply": reply
    }

@app.post("/voice")
async def voice(audio: UploadFile = File(...)):
    # Phase 2: voice input
    # STT → chat pipeline
    pass
