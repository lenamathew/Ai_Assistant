# my-ai-lib-lena

[![PyPI version](https://badge.fury.io/py/my-ai-lib-lena.svg)](https://badge.fury.io/py/my-ai-lib-lena)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A simple and powerful AI helper library for generating intelligent responses using state-of-the-art language models. Perfect for chatbots, content generation, and AI-powered applications.

## 🚀 Features

- **Easy Integration**: Simple API for AI-powered text generation
- **Multiple AI Providers**: Support for OpenAI and Groq APIs
- **Response Formatting**: Built-in text formatting and processing
- **Error Handling**: Graceful error handling for robust applications
- **Lightweight**: Minimal dependencies for fast installation
- **Well Documented**: Comprehensive documentation and examples

## 📦 Installation

Install from PyPI using pip:

```bash
pip install my-ai-lib-lena
```

## 🔑 API Key Setup

Before using the library, you need to set up your AI API key:

### Option 1: Environment Variable (Recommended)
```bash
# For OpenAI
export AI_API_KEY="your-openai-api-key-here"

# For Groq (free alternative)
export GROQ_API_KEY="your-groq-api-key-here"
```

### Option 2: In Your Python Code
```python
import os
os.environ['AI_API_KEY'] = 'your-api-key-here'
```

## 🎯 Quick Start

### Basic Usage

```python
from my_ai_lib import get_response, format_response

# Get AI response
response = get_response("What is artificial intelligence?")
print(response)

# Format the response for better display
formatted = format_response(response)
print(formatted)
```

### Advanced Usage

```python
from my_ai_lib import get_response, format_response, summarize_text

# Generate creative content
story = get_response("Write a short story about a robot learning to paint")
formatted_story = format_response(story)
print(formatted_story)

# Get help with coding
code_help = get_response("How do I create a REST API with Flask?")
print(format_response(code_help))

# Use other available functions
long_text = "..." # Your long text here
summary = summarize_text(long_text)
print(summary)
```

## 📚 API Reference

### `get_response(prompt)`

Sends a prompt to the AI model and returns a generated response.

**Parameters:**
- `prompt` (str): The text prompt to send to the AI model

**Returns:**
- `str`: The AI-generated response text

**Example:**
```python
response = get_response("Explain quantum computing in simple terms")
```

### `format_response(response)`

Formats an AI response for better display and readability.

**Parameters:**
- `response` (str): The raw AI response text

**Returns:**
- `str`: The formatted response text

**Example:**
```python
raw_response = get_response("Tell me a joke")
formatted_joke = format_response(raw_response)
```

### `summarize_text(text)`

Summarizes long text content into key points.

**Parameters:**
- `text` (str): The text content to summarize

**Returns:**
- `str`: A summarized version of the input text

**Example:**
```python
summary = summarize_text("Long article content here...")
```

## 🔧 Configuration

### Using with Different AI Providers

The library supports multiple AI providers. Here's how to configure each:

#### OpenAI (Default)
```python
import os
os.environ['AI_API_KEY'] = 'sk-your-openai-key-here'

from my_ai_lib import get_response
response = get_response("Hello, AI!")
```

#### Groq (Free Alternative)
```python
import os
import requests

# Set Groq API key
os.environ['AI_API_KEY'] = 'gsk-your-groq-key-here'

# Patch for Groq compatibility
original_post = requests.post
def groq_post(url, *args, **kwargs):
    if 'api.openai.com' in url:
        url = url.replace('https://api.openai.com/v1/', 'https://api.groq.com/openai/v1/')
        if 'json' in kwargs and kwargs['json']:
            data = kwargs['json']
            if 'model' in data:
                data['model'] = 'llama-3.1-8b-instant'
            kwargs['json'] = data
    return original_post(url, *args, **kwargs)

requests.post = groq_post

from my_ai_lib import get_response
response = get_response("Hello, AI!")
```

## 🌟 Use Cases

### 1. Chatbot Integration
```python
from my_ai_lib import get_response, format_response

def chatbot_response(user_message):
    ai_response = get_response(f"User says: {user_message}. Please respond helpfully.")
    return format_response(ai_response)

# Example usage
bot_reply = chatbot_response("How's the weather?")
print(bot_reply)
```

### 2. Content Generation
```python
from my_ai_lib import get_response

def generate_blog_post(topic):
    prompt = f"Write a comprehensive blog post about {topic}. Include an introduction, main points, and conclusion."
    return get_response(prompt)

blog_content = generate_blog_post("sustainable energy")
print(blog_content)
```

### 3. Code Assistant
```python
from my_ai_lib import get_response, format_response

def code_helper(programming_question):
    prompt = f"Help with this programming question: {programming_question}. Provide code examples and explanations."
    response = get_response(prompt)
    return format_response(response)

help_text = code_helper("How to implement binary search in Python?")
print(help_text)
```

### 4. Flask Web Application
```python
from flask import Flask, render_template, request
from my_ai_lib import get_response, format_response

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    ai_output = None
    if request.method == 'POST':
        user_input = request.form.get('user_input')
        if user_input:
            raw_output = get_response(user_input)
            ai_output = format_response(raw_output)
    return render_template('index.html', output=ai_output)

if __name__ == '__main__':
    app.run(debug=True)
```

## ⚠️ Error Handling

The library includes built-in error handling for common issues:

```python
from my_ai_lib import get_response

# The library will return error messages for common issues:
response = get_response("")  # Empty prompt
# Returns: "Error: Empty prompt provided"

response = get_response("Hello" * 1000)  # Very long prompt
# Returns: "Error: Prompt too long"

# Network issues are handled gracefully
response = get_response("Hello AI")
if response.startswith("Error:"):
    print(f"Something went wrong: {response}")
else:
    print(f"AI Response: {response}")
```

## 📋 Requirements

- Python 3.8 or higher
- requests >= 2.25.0
- Valid API key (OpenAI or Groq)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👩‍💻 Author

**Lena Mathew**

- PyPI: [my-ai-lib-lena](https://pypi.org/project/my-ai-lib-lena/)
- GitHub: [View on GitHub](https://github.com/your-username/my-ai-lib-lena)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📈 Changelog

### Version 0.1.0
- Initial release
- Basic AI response generation
- Response formatting functionality
- Error handling implementation
- Support for OpenAI API

## 🐛 Support

If you encounter any issues or have questions:

1. Check the [documentation](https://github.com/your-username/my-ai-lib-lena/blob/main/README.md)
2. Search existing [issues](https://github.com/your-username/my-ai-lib-lena/issues)
3. Create a new issue with detailed information

## 📊 Stats

![Downloads](https://pepy.tech/badge/my-ai-lib-lena)
![Downloads](https://pepy.tech/badge/my-ai-lib-lena/month)
![Downloads](https://pepy.tech/badge/my-ai-lib-lena/week)

---

⭐ **If you find this library helpful, please consider giving it a star on GitHub!**