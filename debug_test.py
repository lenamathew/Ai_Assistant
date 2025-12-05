#!/usr/bin/env python3

import traceback
import sys
import os

print("=== Debug Test for my_ai_lib ===")
print(f"Python version: {sys.version}")
print(f"AI_API_KEY set: {'Yes' if os.getenv('AI_API_KEY') else 'No'}")

try:
    print("\n1. Testing import...")
    from my_ai_lib import get_response, format_response
    print("✓ Import successful")
    
    print("\n2. Testing get_response function...")
    result = get_response("Hello")
    print(f"✓ get_response returned: {type(result)} - {repr(result)}")
    
    print("\n3. Testing format_response function...")
    formatted = format_response(result)
    print(f"✓ format_response returned: {type(formatted)} - {repr(formatted)}")
    
except Exception as e:
    print(f"\n❌ Error occurred:")
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {str(e)}")
    print("\n📍 Full traceback:")
    traceback.print_exc()