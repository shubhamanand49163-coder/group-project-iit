import os
from flask import Flask, render_template, request, jsonify
from google import genai

app = Flask(__name__)

# This connects to the Gemini AI
# On Render, we will set this 'GEMINI_API_KEY' later
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route('/')
def home():
    # This tells the app to show your HTML file when you open the site
    return render_template('index.html')

@app.route('/scan', methods=['POST'])
def scan():
    # 1. Get the URL the user typed in the box
    data = request.json
    user_url = data.get('url')
    
    # 2. The instructions for Gemini
    prompt = (
        f"Analyze this URL: {user_url}. "
        "Give it a safety score from 1 to 10 (10 is safest). "
        "Explain any risks like phishing or scams in 2 short sentences. "
        "Return the answer in this JSON format: {'score': 8, 'reason': 'explanation here'}"
    )
    
    # 3. Send the request to Gemini
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=[prompt],
        config={'response_mime_type': 'application/json'}
    )
    
    return response.text

if __name__ == "__main__":
    # This runs the app on your computer for testing
    app.run(debug=True)