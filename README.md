# Malayalam Voice Bus Enquiry + Token Booking Bot

A voice-based bus enquiry and seat booking system supporting Malayalam and code-mixed Malayalam-English.

## Architecture
Voice Input → STT (IndicConformer/Whisper) → Noise Pipeline → MuRIL Intent Extraction → MySQL RAG → Gemini Response → gTTS Output

## Build Phases
- Phase 1: Text chatbot (current)
- Phase 2: Add voice input (STT)
- Phase 3: Add voice output (TTS)
- Phase 4: Clean frontend
- Phase 5: Voice only final product

## Setup
1. Clone repo
2. Copy `.env.example` to `.env` and fill values
3. Create MySQL database named `bus_bot`
4. `pip install -r backend/requirements.txt`
5. `cd backend && uvicorn main:app --reload`
6. Open `frontend/index.html`

## Team
- Person 1: Data & Database
- Person 2: STT + Noise Pipeline
- Person 3: NLP / DL Core (MuRIL)
- Person 4: Backend API
- Person 5: Frontend + Integration
