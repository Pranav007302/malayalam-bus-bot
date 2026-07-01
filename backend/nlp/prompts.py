import google.generativeai as genai
from config import GEMINI_API_KEY
import json

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")

def generate_response(user_query: str, intent: str, slots: dict, db_results: list) -> str:
    prompt = f"""
You are a helpful Malayalam-English bus enquiry assistant for Kerala, India.
The user asked: "{user_query}"
Intent detected: {intent}
Slots extracted: {json.dumps(slots)}
Database returned these buses: {json.dumps(db_results)}

Reply naturally in the same language style the user used (Malayalam, English, or mixed).
Be concise. If no buses found, say so politely.
If buses found, mention departure time, bus type, fare, and seats available.
End with asking if they want to book a seat.
"""
    response = model.generate_content(prompt)
    return response.text.strip()
