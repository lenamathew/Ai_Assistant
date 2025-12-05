import os
# Configure for Groq API instead of OpenAI
# Set your API key as environment variable: set AI_API_KEY=your_groq_api_key_here
if not os.environ.get('AI_API_KEY'):
    print("Warning: AI_API_KEY environment variable not set!")
    print("Please set it using: set AI_API_KEY=your_groq_api_key_here")
    os.environ['AI_API_KEY'] = 'your_groq_api_key_here'  # Replace with your actual key

# Patch the my_ai_lib to use Groq endpoint
import requests
import json

def patch_openai_for_groq():
    """Monkey patch to redirect OpenAI calls to Groq"""
    original_post = requests.post
    
    def groq_post(url, *args, **kwargs):
        # If it's an OpenAI API call, redirect to Groq
        if 'api.openai.com' in url:
            url = url.replace('https://api.openai.com/v1/', 'https://api.groq.com/openai/v1/')
            
            # Update the data to use Groq model
            if 'json' in kwargs and kwargs['json']:
                data = kwargs['json']
                if 'model' in data:
                    data['model'] = 'llama-3.1-8b-instant'  # Use Groq's fast model
                kwargs['json'] = data
        
        return original_post(url, *args, **kwargs)
    
    requests.post = groq_post

# Apply the patch before importing your library
patch_openai_for_groq()

from flask import Flask, render_template, request
from my_ai_lib import get_response, format_response

from flask import Flask, render_template, request, session, flash, jsonify
from my_ai_lib import get_response, format_response
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # For session management

@app.route("/", methods=["GET", "POST"])
def home():
    ai_output = None
    error_message = None
    
    if request.method == "POST":
        user_input = request.form.get("user_input", "").strip()
        
        # Handle empty input
        if not user_input:
            error_message = "Please enter a question or message."
        else:
            try:
                # Get AI response with error handling
                raw_output = get_response(user_input)
                
                # Check if the response indicates an error
                if raw_output.startswith("Error:"):
                    error_message = raw_output
                else:
                    ai_output = format_response(raw_output)
                    
                    # Add to history
                    if 'history' not in session:
                        session['history'] = []
                    
                    session['history'].append({
                        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                        'question': user_input,
                        'response': ai_output
                    })
                    
                    # Keep only last 10 conversations
                    if len(session['history']) > 10:
                        session['history'] = session['history'][-10:]
                    
                    session.modified = True
                    
            except Exception as e:
                error_message = f"Sorry, something went wrong. Please try again later. (Error: {str(e)})"
    
    # Get history for display
    history = session.get('history', [])
    
    return render_template("index.html", 
                         output=ai_output, 
                         error=error_message, 
                         history=history)

@app.route("/clear_history", methods=["POST"])
def clear_history():
    """Clear conversation history"""
    session.pop('history', None)
    return jsonify({'status': 'success'})

if __name__ == "__main__":
    app.run(debug=True)

