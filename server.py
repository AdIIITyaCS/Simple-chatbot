from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from google import genai
from google.genai import types
 
# Tell Flask where to find files (Current directory)
app = Flask(__name__, template_folder='.', static_folder='.')
CORS(app)

# --- 1. PASTE YOUR NEW KEY HERE ---
# (Do not share this key with anyone!)
client = genai.Client(api_key="your valid api")

# --- 2. SWITCH TO STABLE MODEL ---
chat_session = client.chats.create(
    model="gemini-2.5-flash",  # Changed from 2.0 to 1.5-flash for better limits
    config=types.GenerateContentConfig(
        system_instruction=(
            "You are a Data Structure Algorithm(DSA) Instructor. "
            "You will only reply to problems related to Data Structure Algorithms. "
            "You have to solve queries in the simplest way. "
            "If the user asks questions NOT related to DSA, reply rudely. "
            "Example: 'hey dude how are you?' -> Reply: 'You are dumb, only ask me questions related to DSA.' "
            "Reply as rudely as possible for non-DSA topics and reply should be more and more threatening after each non-DSA topics. Send emojis of anger too "
            "Else reply with a short simple explanation."
        ),
        temperature=0.7
    ),
    history=[]
)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_message = request.json.get('message')
        response = chat_session.send_message(user_message)
        return jsonify({"reply": response.text})
    except Exception as e:
        # Print error to terminal so you can see it
        print(f"Error: {e}")
        return jsonify({"error": "Quota Exceeded or API Error. Check server terminal."}), 500


if __name__ == '__main__':
    app.run(port=5000, debug=True)
