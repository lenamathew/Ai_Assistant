# Usage Examples and Tutorials

## Table of Contents

1. [Getting Started](#getting-started)
2. [Basic Examples](#basic-examples)
3. [Advanced Use Cases](#advanced-use-cases)
4. [Integration Examples](#integration-examples)
5. [Best Practices](#best-practices)

---

## Getting Started

### Installation and Setup

```bash
# Install the library
pip install my-ai-lib-lena

# Set up your API key (choose one method)
export AI_API_KEY="your-api-key-here"  # Linux/Mac
set AI_API_KEY=your-api-key-here        # Windows
```

### First AI Request

```python
from my_ai_lib import get_response

# Your first AI interaction
response = get_response("Hello, AI! How are you today?")
print(response)
```

---

## Basic Examples

### 1. Simple Q&A Bot

```python
from my_ai_lib import get_response, format_response

def simple_qa_bot():
    print("Simple Q&A Bot (type 'exit' to quit)")
    
    while True:
        question = input("\nYou: ")
        
        if question.lower() in ['exit', 'quit', 'bye']:
            print("AI: Goodbye! Have a great day!")
            break
        
        if question.strip():
            response = get_response(question)
            formatted = format_response(response)
            print(f"AI: {formatted}")
        else:
            print("AI: Please ask me something!")

# Run the bot
simple_qa_bot()
```

### 2. Text Summarizer

```python
from my_ai_lib import get_response, format_response

def summarize_article(text):
    """Summarize a long article or text."""
    prompt = f"""
    Please summarize the following text in 3-5 key points:
    
    {text}
    
    Format as bullet points.
    """
    
    response = get_response(prompt)
    return format_response(response)

# Example usage
article = """
Artificial Intelligence (AI) has emerged as one of the most transformative 
technologies of the 21st century. From healthcare to transportation, AI is 
revolutionizing how we work, live, and interact with technology. Machine 
learning algorithms can now process vast amounts of data to identify patterns 
and make predictions that were previously impossible...
"""

summary = summarize_article(article)
print("Article Summary:")
print(summary)
```

### 3. Code Helper

```python
from my_ai_lib import get_response, format_response

def code_assistant(programming_question, language="Python"):
    """Get coding help and examples."""
    prompt = f"""
    As a programming expert, help with this {language} question:
    {programming_question}
    
    Please provide:
    1. A clear explanation
    2. Code example(s)
    3. Best practices
    """
    
    response = get_response(prompt)
    return format_response(response)

# Example usage
question = "How do I create a REST API with Flask?"
help_text = code_assistant(question)
print("Coding Help:")
print(help_text)
```

---

## Advanced Use Cases

### 1. Content Generation System

```python
from my_ai_lib import get_response, format_response
import json
from datetime import datetime

class ContentGenerator:
    def __init__(self):
        self.generated_content = []
    
    def generate_blog_post(self, topic, tone="professional", length="medium"):
        """Generate a blog post on a given topic."""
        length_guide = {
            "short": "300-500 words",
            "medium": "800-1200 words", 
            "long": "1500-2000 words"
        }
        
        prompt = f"""
        Write a {tone} blog post about {topic}.
        Length: {length_guide[length]}
        
        Include:
        - Engaging title
        - Introduction
        - 3-5 main points with explanations
        - Conclusion
        - Call to action
        """
        
        response = get_response(prompt)
        formatted = format_response(response)
        
        # Save to history
        content_item = {
            "timestamp": datetime.now().isoformat(),
            "topic": topic,
            "tone": tone,
            "length": length,
            "content": formatted
        }
        self.generated_content.append(content_item)
        
        return formatted
    
    def generate_social_posts(self, topic, platforms=["twitter", "linkedin"]):
        """Generate social media posts for different platforms."""
        posts = {}
        
        for platform in platforms:
            if platform == "twitter":
                prompt = f"Write a engaging Twitter thread (5-7 tweets) about {topic}. Use hashtags appropriately."
            elif platform == "linkedin":
                prompt = f"Write a professional LinkedIn post about {topic}. Make it engaging and thought-provoking."
            elif platform == "instagram":
                prompt = f"Write an Instagram caption about {topic}. Include relevant hashtags and call to action."
            
            response = get_response(prompt)
            posts[platform] = format_response(response)
        
        return posts
    
    def save_content_history(self, filename="content_history.json"):
        """Save generated content to file."""
        with open(filename, 'w') as f:
            json.dump(self.generated_content, f, indent=2)

# Example usage
generator = ContentGenerator()

# Generate blog post
blog_post = generator.generate_blog_post("Sustainable Technology", "professional", "medium")
print("Generated Blog Post:")
print(blog_post[:200] + "...\n")

# Generate social media posts
social_posts = generator.generate_social_posts("Remote Work Benefits")
for platform, content in social_posts.items():
    print(f"{platform.title()} Post:")
    print(content[:150] + "...\n")
```

### 2. Customer Service Assistant

```python
from my_ai_lib import get_response, format_response
import re
from datetime import datetime

class CustomerServiceAI:
    def __init__(self, company_name="Your Company"):
        self.company_name = company_name
        self.conversation_history = []
    
    def classify_inquiry(self, message):
        """Classify the type of customer inquiry."""
        prompt = f"""
        Classify this customer inquiry into one of these categories:
        - billing
        - technical_support
        - product_info
        - complaint
        - compliment
        - general
        
        Customer message: "{message}"
        
        Respond with just the category name.
        """
        
        response = get_response(prompt).strip().lower()
        return response
    
    def handle_inquiry(self, customer_message, customer_name="Customer"):
        """Handle a customer service inquiry."""
        category = self.classify_inquiry(customer_message)
        
        prompt = f"""
        You are a helpful customer service representative for {self.company_name}.
        
        Customer inquiry type: {category}
        Customer message: "{customer_message}"
        
        Provide a helpful, professional response that:
        1. Acknowledges their concern
        2. Provides relevant information or next steps
        3. Maintains a friendly, professional tone
        4. Ends with an offer to help further if needed
        """
        
        response = get_response(prompt)
        formatted_response = format_response(response)
        
        # Log conversation
        conversation_entry = {
            "timestamp": datetime.now().isoformat(),
            "customer_name": customer_name,
            "category": category,
            "inquiry": customer_message,
            "response": formatted_response
        }
        self.conversation_history.append(conversation_entry)
        
        return formatted_response, category
    
    def generate_followup_email(self, inquiry_type, customer_name):
        """Generate a follow-up email template."""
        prompt = f"""
        Write a professional follow-up email for a {inquiry_type} inquiry.
        Customer name: {customer_name}
        Company: {self.company_name}
        
        Include:
        - Appropriate subject line
        - Professional greeting
        - Reference to previous interaction
        - Additional resources if applicable
        - Contact information for further help
        """
        
        response = get_response(prompt)
        return format_response(response)

# Example usage
cs_ai = CustomerServiceAI("TechFlow Solutions")

# Handle customer inquiries
inquiries = [
    "I can't log into my account and I need to access my files urgently!",
    "What's the difference between your Pro and Enterprise plans?",
    "I love your new feature update! The interface is so much better now."
]

for inquiry in inquiries:
    print(f"Customer: {inquiry}")
    response, category = cs_ai.handle_inquiry(inquiry)
    print(f"Category: {category}")
    print(f"Response: {response}\n")
    print("-" * 50)
```

### 3. Educational Tutor System

```python
from my_ai_lib import get_response, format_response
import random

class AITutor:
    def __init__(self, subject="General"):
        self.subject = subject
        self.student_progress = {}
    
    def explain_concept(self, concept, difficulty_level="intermediate"):
        """Explain a concept at appropriate difficulty level."""
        prompt = f"""
        As an expert tutor in {self.subject}, explain "{concept}" at a {difficulty_level} level.
        
        Structure your explanation with:
        1. Simple definition
        2. Key components or principles
        3. Real-world example
        4. Common misconceptions to avoid
        5. Practice suggestion
        
        Make it engaging and easy to understand.
        """
        
        response = get_response(prompt)
        return format_response(response)
    
    def generate_quiz(self, topic, num_questions=5):
        """Generate a quiz on a given topic."""
        prompt = f"""
        Create a {num_questions}-question quiz about {topic}.
        
        Format each question as:
        Q1: [Question]
        A) [Option A]
        B) [Option B] 
        C) [Option C]
        D) [Option D]
        Correct Answer: [Letter]
        
        Include a mix of difficulty levels and question types.
        """
        
        response = get_response(prompt)
        return format_response(response)
    
    def provide_feedback(self, student_answer, correct_answer, question):
        """Provide personalized feedback on student answers."""
        prompt = f"""
        A student answered a question about {self.subject}.
        
        Question: {question}
        Student's answer: {student_answer}
        Correct answer: {correct_answer}
        
        Provide encouraging feedback that:
        1. Acknowledges what they got right (if anything)
        2. Gently corrects misconceptions
        3. Explains the correct answer
        4. Suggests how to remember it better
        5. Encourages continued learning
        """
        
        response = get_response(prompt)
        return format_response(response)
    
    def create_study_plan(self, topics, timeframe="1 week"):
        """Create a personalized study plan."""
        topics_str = ", ".join(topics)
        
        prompt = f"""
        Create a {timeframe} study plan for these {self.subject} topics:
        {topics_str}
        
        Include:
        - Daily study schedule
        - Time allocations for each topic
        - Recommended study methods
        - Practice activities
        - Review sessions
        - Assessment checkpoints
        """
        
        response = get_response(prompt)
        return format_response(response)

# Example usage
tutor = AITutor("Python Programming")

# Explain a concept
explanation = tutor.explain_concept("Object-Oriented Programming", "beginner")
print("Concept Explanation:")
print(explanation)
print("\n" + "="*50 + "\n")

# Generate a quiz
quiz = tutor.generate_quiz("Python Functions", 3)
print("Generated Quiz:")
print(quiz)
print("\n" + "="*50 + "\n")

# Create study plan
study_plan = tutor.create_study_plan([
    "Variables and Data Types",
    "Control Structures", 
    "Functions",
    "Object-Oriented Programming"
], "2 weeks")
print("Study Plan:")
print(study_plan)
```

---

## Integration Examples

### 1. Discord Bot Integration

```python
import discord
from my_ai_lib import get_response, format_response
import asyncio

class AIDiscordBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(intents=intents)
    
    async def on_ready(self):
        print(f'{self.user} has connected to Discord!')
    
    async def on_message(self, message):
        # Don't respond to own messages
        if message.author == self.user:
            return
        
        # Only respond to messages that mention the bot
        if self.user in message.mentions:
            # Remove the mention from the message
            content = message.content.replace(f'<@{self.user.id}>', '').strip()
            
            if content:
                # Get AI response
                ai_response = get_response(content)
                formatted_response = format_response(ai_response)
                
                # Send response (split if too long for Discord)
                if len(formatted_response) > 2000:
                    chunks = [formatted_response[i:i+2000] 
                             for i in range(0, len(formatted_response), 2000)]
                    for chunk in chunks:
                        await message.channel.send(chunk)
                else:
                    await message.channel.send(formatted_response)

# To run: bot = AIDiscordBot(); bot.run('YOUR_BOT_TOKEN')
```

### 2. Telegram Bot Integration

```python
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from my_ai_lib import get_response, format_response

# Enable logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                   level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    await update.message.reply_text(
        'Hi! I\'m an AI assistant. Send me any message and I\'ll help you!'
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    help_text = """
    Available commands:
    /start - Start the bot
    /help - Show this help message
    
    Just send me any message and I'll respond with AI-generated content!
    """
    await update.message.reply_text(help_text)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle incoming messages and respond with AI."""
    user_message = update.message.text
    
    # Show typing indicator
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, 
                                      action="typing")
    
    # Get AI response
    ai_response = get_response(user_message)
    formatted_response = format_response(ai_response)
    
    # Send response
    await update.message.reply_text(formatted_response)

def main() -> None:
    """Start the bot."""
    # Create the Application
    application = Application.builder().token("YOUR_BOT_TOKEN").build()
    
    # Register handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Run the bot
    application.run_polling()

if __name__ == '__main__':
    main()
```

### 3. Streamlit Web App

```python
import streamlit as st
from my_ai_lib import get_response, format_response
import time

# Page configuration
st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# Title and description
st.title("🤖 AI Assistant")
st.markdown("Ask me anything and I'll provide helpful responses!")

# Sidebar for settings
with st.sidebar:
    st.header("Settings")
    response_style = st.selectbox(
        "Response Style",
        ["Professional", "Casual", "Creative", "Technical"]
    )
    
    max_length = st.slider("Max Response Length", 50, 500, 200)

# Main chat interface
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("What would you like to know?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Modify prompt based on style
            styled_prompt = f"""
            Respond in a {response_style.lower()} style to this question: {prompt}
            Keep the response under {max_length} words.
            """
            
            response = get_response(styled_prompt)
            formatted_response = format_response(response)
            
            st.markdown(formatted_response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": formatted_response})

# Clear chat button
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Export chat
if st.sidebar.button("Export Chat"):
    chat_export = "\n\n".join([
        f"{msg['role'].title()}: {msg['content']}" 
        for msg in st.session_state.messages
    ])
    
    st.sidebar.download_button(
        label="Download Chat History",
        data=chat_export,
        file_name="chat_history.txt",
        mime="text/plain"
    )
```

---

## Best Practices

### 1. Error Handling and Retries

```python
import time
import logging
from my_ai_lib import get_response, format_response

def robust_ai_request(prompt, max_retries=3, backoff_factor=2):
    """Make an AI request with retry logic and exponential backoff."""
    
    for attempt in range(max_retries):
        try:
            response = get_response(prompt)
            
            # Check if response indicates an error
            if response.startswith("Error:"):
                if "rate limit" in response.lower():
                    wait_time = backoff_factor ** attempt
                    logging.warning(f"Rate limit hit, waiting {wait_time} seconds...")
                    time.sleep(wait_time)
                    continue
                else:
                    logging.error(f"AI Error: {response}")
                    return None
            
            return format_response(response)
            
        except Exception as e:
            logging.error(f"Attempt {attempt + 1} failed: {str(e)}")
            if attempt < max_retries - 1:
                wait_time = backoff_factor ** attempt
                time.sleep(wait_time)
    
    return None

# Usage
response = robust_ai_request("What is machine learning?")
if response:
    print(response)
else:
    print("Failed to get AI response after multiple attempts")
```

### 2. Response Caching

```python
import hashlib
import json
import os
from datetime import datetime, timedelta
from my_ai_lib import get_response, format_response

class AICache:
    def __init__(self, cache_dir="ai_cache", cache_duration_hours=24):
        self.cache_dir = cache_dir
        self.cache_duration = timedelta(hours=cache_duration_hours)
        
        # Create cache directory if it doesn't exist
        os.makedirs(cache_dir, exist_ok=True)
    
    def _get_cache_key(self, prompt):
        """Generate a cache key for the prompt."""
        return hashlib.md5(prompt.encode()).hexdigest()
    
    def _get_cache_path(self, cache_key):
        """Get the cache file path for a key."""
        return os.path.join(self.cache_dir, f"{cache_key}.json")
    
    def get_cached_response(self, prompt):
        """Get cached response if available and not expired."""
        cache_key = self._get_cache_key(prompt)
        cache_path = self._get_cache_path(cache_key)
        
        if os.path.exists(cache_path):
            try:
                with open(cache_path, 'r') as f:
                    cache_data = json.load(f)
                
                # Check if cache is still valid
                cached_time = datetime.fromisoformat(cache_data['timestamp'])
                if datetime.now() - cached_time < self.cache_duration:
                    return cache_data['response']
                
            except (json.JSONDecodeError, KeyError, ValueError):
                # Remove corrupted cache file
                os.remove(cache_path)
        
        return None
    
    def cache_response(self, prompt, response):
        """Cache the response for a prompt."""
        cache_key = self._get_cache_key(prompt)
        cache_path = self._get_cache_path(cache_key)
        
        cache_data = {
            'prompt': prompt,
            'response': response,
            'timestamp': datetime.now().isoformat()
        }
        
        with open(cache_path, 'w') as f:
            json.dump(cache_data, f)
    
    def get_response_with_cache(self, prompt):
        """Get AI response using cache when possible."""
        # Try to get from cache first
        cached_response = self.get_cached_response(prompt)
        if cached_response:
            return cached_response
        
        # Get fresh response
        response = get_response(prompt)
        formatted = format_response(response)
        
        # Cache the response if successful
        if not response.startswith("Error:"):
            self.cache_response(prompt, formatted)
        
        return formatted

# Usage
cache = AICache()

# These will be cached for reuse
response1 = cache.get_response_with_cache("What is Python?")
response2 = cache.get_response_with_cache("What is Python?")  # This will use cache

print(f"First response: {response1[:50]}...")
print(f"Second response (cached): {response2[:50]}...")
```

### 3. Batch Processing and Rate Limiting

```python
import time
import threading
from queue import Queue
from concurrent.futures import ThreadPoolExecutor
from my_ai_lib import get_response, format_response

class BatchAIProcessor:
    def __init__(self, max_workers=3, requests_per_minute=30):
        self.max_workers = max_workers
        self.rate_limit = requests_per_minute
        self.request_queue = Queue()
        self.results = {}
        self.last_request_time = 0
        self.lock = threading.Lock()
    
    def _rate_limited_request(self, prompt, request_id):
        """Make a rate-limited request."""
        with self.lock:
            # Calculate time to wait to respect rate limit
            current_time = time.time()
            time_since_last = current_time - self.last_request_time
            min_interval = 60.0 / self.rate_limit
            
            if time_since_last < min_interval:
                sleep_time = min_interval - time_since_last
                time.sleep(sleep_time)
            
            self.last_request_time = time.time()
        
        # Make the request
        response = get_response(prompt)
        formatted = format_response(response)
        
        # Store result
        self.results[request_id] = {
            'prompt': prompt,
            'response': formatted,
            'success': not response.startswith("Error:")
        }
        
        return formatted
    
    def process_batch(self, prompts):
        """Process multiple prompts in batch with rate limiting."""
        self.results = {}
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all tasks
            futures = []
            for i, prompt in enumerate(prompts):
                future = executor.submit(self._rate_limited_request, prompt, i)
                futures.append(future)
            
            # Wait for all tasks to complete
            for future in futures:
                future.result()
        
        # Return results in order
        return [self.results[i] for i in range(len(prompts))]

# Usage
processor = BatchAIProcessor(max_workers=2, requests_per_minute=20)

prompts = [
    "What is artificial intelligence?",
    "Explain machine learning",
    "What are neural networks?",
    "How does deep learning work?",
    "What is natural language processing?"
]

print("Processing batch of prompts...")
start_time = time.time()

results = processor.process_batch(prompts)

end_time = time.time()
print(f"Processed {len(prompts)} prompts in {end_time - start_time:.2f} seconds")

for i, result in enumerate(results):
    status = "✓" if result['success'] else "✗"
    print(f"{status} {result['prompt'][:30]}...")
    if result['success']:
        print(f"   Response: {result['response'][:100]}...")
    print()
```

This comprehensive documentation provides everything users need to effectively use your `my-ai-lib-lena` library, from basic usage to advanced integration patterns!