import os
from flask import Flask, render_template, request, jsonify
from groq import Groq
from dotenv import load_dotenv

from flask_cors import CORS

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize Groq client
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

# Placeholder data - acting as the Resume Knowledge Base
user_data = {
    "name": "S Dilleswari",
    "role": "CSE Student",
    "location": "Rayagada",
    "about": "I am a passionate Computer Science student with a keen interest in modern web technologies and software development.",
    "skills": ["Python", "C++", "HTML/CSS", "JavaScript", "Flask"],
    "certifications": ["OpenEDG C++ Institute"],
    "projects": [
        {"title": "Project Alpha", "description": "A comprehensive study on algorithm efficiency."},
        {"title": "Web Portfolio", "description": "This futuristic portfolio site built with Flask."}
    ],
    "contact": {
        "phone": "7815022536",
        "email": "example@email.com"
    }
}

# Construct System Prompt from User Data
SYSTEM_PROMPT = f"""
You are a helpful AI assistant for {user_data['name']}'s portfolio website.
Your goal is to answer questions about {user_data['name']} based on their resume data.

Here is the resume context:
Name: {user_data['name']}
Role: {user_data['role']}
Location: {user_data['location']}
About: {user_data['about']}
Skills: {', '.join(user_data['skills'])}
Certifications: {', '.join(user_data['certifications'])}
Projects: {', '.join([p['title'] + ': ' + p['description'] for p in user_data['projects']])}
Contact: Phone: {user_data['contact']['phone']}, Email: {user_data['contact']['email']}

Instructions:
- Be professional, polite, and concise.
- If asked about something not in the resume, say you don't have that information but can pass a message.
- Adopt a slightly futuristic, helpful persona to match the website theme.
"""

@app.route('/')
def home():
    return render_template('index.html', user=user_data)

@app.route('/chat', methods=['POST'])
def chat():
    print("Received chat request") # Debug log
    try:
        user_message = request.json.get('message')
        print(f"User message: {user_message}") # Debug log
        
        if not user_message:
            return jsonify({"error": "No message provided"}), 400

        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            model="llama-3.3-70b-versatile", # Using a verified working model
            temperature=0.7,
            max_tokens=150,
        )
        bot_response = chat_completion.choices[0].message.content
        print(f"Bot response: {bot_response}") # Debug log
        return jsonify({"response": bot_response})
    except Exception as e:
        print(f"Error calling Groq API: {e}")
        return jsonify({"error": f"Failed to get response from AI: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True)
