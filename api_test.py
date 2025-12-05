#!/usr/bin/env python3

import requests
import os
import json

# Test the OpenAI API directly to see what's happening
api_key = os.getenv('AI_API_KEY')

if not api_key:
    print("❌ No API key found")
    exit(1)

print("=== Direct OpenAI API Test ===")
print(f"API Key: {api_key[:10]}...{api_key[-10:]}")

# Test the API endpoint
url = "https://api.openai.com/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

data = {
    "model": "gpt-3.5-turbo",
    "messages": [
        {"role": "user", "content": "Hello, test message"}
    ],
    "max_tokens": 50
}

try:
    print(f"\n🔄 Making API request to {url}")
    response = requests.post(url, headers=headers, json=data)
    
    print(f"📊 Response Status: {response.status_code}")
    print(f"📊 Response Headers: {dict(response.headers)}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ Success! Response keys: {list(result.keys())}")
        if 'choices' in result:
            print(f"✅ 'choices' field found with {len(result['choices'])} items")
            if result['choices']:
                print(f"✅ First choice: {result['choices'][0]}")
        else:
            print(f"❌ No 'choices' field found. Full response: {result}")
    else:
        print(f"❌ API Error: {response.status_code}")
        try:
            error_data = response.json()
            print(f"❌ Error details: {error_data}")
        except:
            print(f"❌ Raw error: {response.text}")
            
except Exception as e:
    print(f"❌ Request failed: {str(e)}")
    import traceback
    traceback.print_exc()