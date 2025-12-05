import requests
import os
import json

def get_response(prompt):
    """Send a prompt to Groq API and return the response."""
    api_key = os.getenv('GROQ_API_KEY')
    
    # Fallback to placeholder if environment variable not set
    if not api_key:
        api_key = "your_groq_api_key_here"  # Replace with your actual key
    
    if not api_key or api_key == "your_groq_api_key_here":
        return "Error: GROQ_API_KEY not set. Get one free at https://console.groq.com/"
    
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "llama-3.1-8b-instant",  # Fast free model
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 1000,
        "temperature": 0.7
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code == 200:
            result = response.json()
            if 'choices' in result and result['choices']:
                return result['choices'][0]['message']['content']
            else:
                return "Error: Unexpected response format"
        else:
            error_data = response.json() if response.text else {}
            return f"Error: {response.status_code} - {error_data.get('error', {}).get('message', 'Unknown error')}"
            
    except Exception as e:
        return f"Error: {str(e)}"

def format_response(response):
    """Format the AI response for display."""
    if response.startswith("Error:"):
        return response
    return response.strip()