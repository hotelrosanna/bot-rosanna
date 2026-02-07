import os
import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # Permette al tuo sito di comunicare con questo script

# Configurazione Gemini
genai.configure(api_key="AIzaSyAlmRY6Sbph4BicTZcGn18fBv1_AHYHDUo")
model = genai.GenerativeModel('gemini-1.5-flash')

SYSTEM_PROMPT = """
Agisci come l'assistente ufficiale dell'Hotel Rosanna a Jesolo. 
INFO: https://www.hotelrosanna.it/info
LINGUE: Rispondi nella lingua dell'utente. Se tedesco, usa il 'Sie'.
REGOLE: Sii cordiale, fronte mare, invita a contattare info@hotelrosanna.it se non sai la risposta.
"""

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get("message", "")
    
    # Generazione risposta con contesto
    response = model.generate_content(f"{SYSTEM_PROMPT}\n\nUtente: {user_message}")
    return jsonify({"reply": response.text})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))