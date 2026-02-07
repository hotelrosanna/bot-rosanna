import os
import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

# ABILITA CORS PER TUTTI (Fondamentale per evitare l'errore di connessione)
CORS(app, resources={r"/*": {"origins": "*"}})

# Configurazione Gemini (La tua chiave è già qui)
genai.configure(api_key="AIzaSyAlmRY6Sbph4BicTZcGn18fBv1_AHYHDUo")
model = genai.GenerativeModel('gemini-1.5-flash')

SYSTEM_PROMPT = """
Sei l'assistente dell'Hotel Rosanna a Jesolo.
Rispondi in modo breve e cordiale.
INFO: https://www.hotelrosanna.it/info
"""

@app.route('/', methods=['GET'])
def home():
    return "Il Server Gemini è ATTIVO! Usa /chat per parlare."

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get("message", "")
        if not user_message:
            return jsonify({"reply": "Non ho capito, puoi ripetere?"})

        response = model.generate_content(f"{SYSTEM_PROMPT}\n\nUtente: {user_message}")
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"reply": f"Errore interno: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))
