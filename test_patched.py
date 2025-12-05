import os
# Set Groq API key - replace with your actual key
os.environ['AI_API_KEY'] = 'your_groq_api_key_here'

# Patch requests to redirect OpenAI calls to Groq
import requests
import json

original_post = requests.post

def groq_post(url, *args, **kwargs):
    """Redirect OpenAI API calls to Groq"""
    if 'api.openai.com' in url:
        print(f"Redirecting {url} to Groq...")
        url = url.replace('https://api.openai.com/v1/', 'https://api.groq.com/openai/v1/')
        
        # Update model to Groq model
        if 'json' in kwargs and kwargs['json']:
            data = kwargs['json']
            if 'model' in data:
                print(f"Changing model from {data['model']} to llama-3.1-8b-instant")
                data['model'] = 'llama-3.1-8b-instant'
            kwargs['json'] = data
    
    return original_post(url, *args, **kwargs)

requests.post = groq_post

# Now import and test your library
try:
    from my_ai_lib import get_response, format_response
    print("Successfully imported your library!")
    
    response = get_response("Tell me a short joke")
    print(f"Response: {response}")
    
    formatted = format_response(response)
    print(f"Formatted: {formatted}")
    
except Exception as e:
    import traceback
    print(f"Error: {e}")
    traceback.print_exc()