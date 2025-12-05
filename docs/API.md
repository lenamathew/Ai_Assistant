# API Documentation

## Overview

The `my-ai-lib-lena` library provides a simple interface for interacting with AI language models. The library is designed to be lightweight, easy to use, and robust for production applications.

## Core Functions

### `get_response(prompt)`

The primary function for generating AI responses.

#### Signature
```python
def get_response(prompt: str) -> str
```

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `prompt` | `str` | Yes | The text prompt to send to the AI model. Should be a clear, well-formed question or instruction. |

#### Returns

| Type | Description |
|------|-------------|
| `str` | The AI-generated response text. If an error occurs, returns an error message starting with "Error:" |

#### Examples

**Basic Question:**
```python
from my_ai_lib import get_response

response = get_response("What is the capital of France?")
print(response)
# Output: "The capital of France is Paris."
```

**Creative Writing:**
```python
response = get_response("Write a haiku about programming")
print(response)
# Output: "Code flows like water\nLogic shapes digital dreams\nBugs teach us wisdom"
```

**Technical Help:**
```python
response = get_response("Explain REST APIs in simple terms")
print(response)
# Output: "REST APIs are like waiters in a restaurant..."
```

#### Error Handling

The function gracefully handles various error conditions:

```python
# Empty prompt
response = get_response("")
# Returns: "Error: Empty prompt provided"

# Network issues
response = get_response("Hello")
if response.startswith("Error:"):
    print("An error occurred:", response)
```

---

### `format_response(response)`

Formats AI responses for better readability and display.

#### Signature
```python
def format_response(response: str) -> str
```

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `response` | `str` | Yes | The raw AI response text to format |

#### Returns

| Type | Description |
|------|-------------|
| `str` | The formatted response with improved spacing, capitalization, and structure |

#### Examples

**Basic Formatting:**
```python
from my_ai_lib import get_response, format_response

raw_response = get_response("tell me about python programming")
formatted = format_response(raw_response)
print(formatted)
# Output: Properly capitalized and formatted text
```

**Chain Usage:**
```python
def ask_ai(question):
    raw = get_response(question)
    return format_response(raw)

answer = ask_ai("How does machine learning work?")
print(answer)
```

---

### `summarize_text(text)`

Summarizes long text content into key points.

#### Signature
```python
def summarize_text(text: str) -> str
```

#### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `text` | `str` | Yes | The text content to summarize. Works best with longer texts (100+ words) |

#### Returns

| Type | Description |
|------|-------------|
| `str` | A condensed summary of the input text highlighting key points |

#### Examples

**Article Summary:**
```python
from my_ai_lib import summarize_text

article = """
Artificial Intelligence (AI) is transforming industries worldwide...
[long article content]
"""

summary = summarize_text(article)
print(summary)
# Output: "Key points: AI is transforming industries, main applications include..."
```

---

## Module Structure

The library is organized as follows:

```
my_ai_lib/
├── __init__.py          # Main exports
├── core.py              # Core functionality
└── utils.py             # Utility functions
```

### Import Patterns

**Standard Import:**
```python
from my_ai_lib import get_response, format_response, summarize_text
```

**Alternative Import:**
```python
import my_ai_lib as ai

response = ai.get_response("Hello")
formatted = ai.format_response(response)
```

**Core Module Import:**
```python
from my_ai_lib.core import get_response
```

## Configuration

### Environment Variables

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `AI_API_KEY` | API key for AI service (OpenAI/Groq) | Yes | None |
| `AI_MODEL` | Model to use for responses | No | `gpt-4o-mini` |
| `AI_MAX_TOKENS` | Maximum tokens per response | No | `1000` |

### Setting API Key

**Method 1: Environment Variable**
```bash
export AI_API_KEY="your-api-key-here"
```

**Method 2: Python Code**
```python
import os
os.environ['AI_API_KEY'] = 'your-api-key-here'
```

**Method 3: .env File**
```python
# Create .env file
AI_API_KEY=your-api-key-here

# Load in Python
from dotenv import load_dotenv
load_dotenv()
```

## Advanced Usage

### Custom Error Handling

```python
from my_ai_lib import get_response
import logging

def safe_ai_request(prompt):
    try:
        response = get_response(prompt)
        
        if response.startswith("Error:"):
            logging.error(f"AI Error: {response}")
            return "I'm sorry, I couldn't process that request."
        
        return response
        
    except Exception as e:
        logging.exception("Unexpected error in AI request")
        return "An unexpected error occurred."

# Usage
result = safe_ai_request("What is AI?")
print(result)
```

### Batch Processing

```python
from my_ai_lib import get_response, format_response

def process_questions(questions):
    results = []
    
    for question in questions:
        response = get_response(question)
        formatted = format_response(response)
        results.append({
            'question': question,
            'answer': formatted
        })
    
    return results

# Usage
questions = [
    "What is Python?",
    "How does AI work?",
    "Explain machine learning"
]

answers = process_questions(questions)
for qa in answers:
    print(f"Q: {qa['question']}")
    print(f"A: {qa['answer']}\n")
```

### Integration with Web Frameworks

**Flask Integration:**
```python
from flask import Flask, jsonify, request
from my_ai_lib import get_response, format_response

app = Flask(__name__)

@app.route('/api/ask', methods=['POST'])
def ask_ai():
    data = request.get_json()
    question = data.get('question', '')
    
    if not question:
        return jsonify({'error': 'No question provided'}), 400
    
    response = get_response(question)
    formatted = format_response(response)
    
    return jsonify({
        'question': question,
        'answer': formatted
    })

if __name__ == '__main__':
    app.run(debug=True)
```

**FastAPI Integration:**
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from my_ai_lib import get_response, format_response

app = FastAPI()

class Question(BaseModel):
    text: str

class Answer(BaseModel):
    question: str
    answer: str

@app.post("/ask", response_model=Answer)
async def ask_question(question: Question):
    if not question.text.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    
    response = get_response(question.text)
    
    if response.startswith("Error:"):
        raise HTTPException(status_code=500, detail=response)
    
    formatted = format_response(response)
    
    return Answer(question=question.text, answer=formatted)
```

## Performance Considerations

### Response Times
- Average response time: 1-3 seconds
- Factors affecting speed:
  - Prompt length
  - Model complexity
  - Network conditions
  - API provider

### Rate Limits
- OpenAI: Varies by plan
- Groq: 14,400 requests/day (free tier)

### Best Practices

1. **Keep prompts concise** - Shorter prompts = faster responses
2. **Cache responses** - Store frequently asked questions
3. **Handle errors gracefully** - Always check for error responses
4. **Use async patterns** - For multiple requests

```python
import asyncio
import aiohttp
from my_ai_lib import get_response

async def async_ai_request(session, prompt):
    # Implementation would depend on async version of library
    pass

async def process_multiple_questions(questions):
    async with aiohttp.ClientSession() as session:
        tasks = [async_ai_request(session, q) for q in questions]
        responses = await asyncio.gather(*tasks)
        return responses
```

## Troubleshooting

### Common Issues

**1. "Error: API key not found"**
```python
# Solution: Set your API key
import os
os.environ['AI_API_KEY'] = 'your-key-here'
```

**2. "Error: Network timeout"**
```python
# Solution: Check internet connection and retry
import time
def retry_request(prompt, max_retries=3):
    for i in range(max_retries):
        response = get_response(prompt)
        if not response.startswith("Error:"):
            return response
        time.sleep(2 ** i)  # Exponential backoff
    return "Error: Max retries exceeded"
```

**3. "Error: Rate limit exceeded"**
```python
# Solution: Implement rate limiting
import time
from functools import wraps

def rate_limit(calls_per_minute=60):
    def decorator(func):
        last_called = [0]
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            left_to_wait = 60.0 / calls_per_minute - elapsed
            if left_to_wait > 0:
                time.sleep(left_to_wait)
            ret = func(*args, **kwargs)
            last_called[0] = time.time()
            return ret
        return wrapper
    return decorator

@rate_limit(30)  # 30 calls per minute
def limited_ai_request(prompt):
    return get_response(prompt)
```

## Testing

### Unit Testing Example

```python
import unittest
from unittest.mock import patch, MagicMock
from my_ai_lib import get_response, format_response

class TestMyAILib(unittest.TestCase):
    
    @patch('my_ai_lib.core.requests.post')
    def test_get_response_success(self, mock_post):
        # Mock successful API response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'choices': [{'message': {'content': 'Test response'}}]
        }
        mock_post.return_value = mock_response
        
        result = get_response("Test prompt")
        self.assertEqual(result, "Test response")
    
    def test_format_response(self):
        input_text = "hello world"
        result = format_response(input_text)
        # Test that formatting works as expected
        self.assertNotEqual(result, input_text)
    
    def test_empty_prompt(self):
        result = get_response("")
        self.assertTrue(result.startswith("Error:"))

if __name__ == '__main__':
    unittest.main()
```

## Version History

| Version | Changes |
|---------|---------|
| 0.1.0 | Initial release with basic functionality |

## Contributing

See the main [README.md](README.md) file for contribution guidelines.