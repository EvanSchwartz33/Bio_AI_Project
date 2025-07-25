#!/usr/bin/env python3
"""
Test script to verify Qwen API configuration and connectivity
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

def test_qwen_api():
    """Test the Qwen API with current configuration"""
    
    print("QWEN API CONNECTIVITY TEST")
    print("=" * 30)
    
    # Get configuration
    api_key = os.getenv('QWEN_API_KEY')
    base_url = os.getenv('QWEN_BASE_URL', 'https://dashscope-intl.aliyuncs.com/compatible-mode/v1')
    
    print(f"API Key: {'Present' if api_key else 'Missing'}")
    print(f"Base URL: {base_url}")
    
    if not api_key:
        print("ERROR: No API key found!")
        return False
    
    print(f"API Key preview: {api_key[:10]}...{api_key[-5:]}")
    
    # Test the API call
    session = requests.Session()
    session.headers.update({
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    })
    
    test_payload = {
        'model': 'qwen-max-2025-01-25',
        'messages': [
            {'role': 'user', 'content': 'Hello, please respond with "API test successful"'}
        ],
        'max_tokens': 50
    }
    
    print("\nTesting API call...")
    print(f"URL: {base_url}/chat/completions")
    print(f"Headers: {dict(session.headers)}")
    
    try:
        response = session.post(f'{base_url}/chat/completions', json=test_payload)
        
        print(f"Response Status: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            result = response.json()
            print("API call successful!")
            print(f"Response: {result.get('choices', [{}])[0].get('message', {}).get('content', 'No content')}")
            print(f"Full response structure: {list(result.keys())}")
            return True
        else:
            print(f"API call failed!")
            print(f"Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"API call exception: {e}")
        return False

def test_alternative_endpoints():
    """Test alternative Qwen API endpoints"""
    
    print("\nTESTING ALTERNATIVE ENDPOINTS")
    print("=" * 35)
    
    api_key = os.getenv('QWEN_API_KEY')
    if not api_key:
        return
    
    endpoints = [
        'https://dashscope-intl.aliyuncs.com/compatible-mode/v1',
        'https://dashscope.aliyuncs.com/compatible-mode/v1',
        'https://dashscope-intl.aliyuncs.com/api/v1',
        'https://dashscope.aliyuncs.com/api/v1'
    ]
    
    for endpoint in endpoints:
        print(f"\nTesting: {endpoint}")
        
        session = requests.Session()
        session.headers.update({
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        })
        
        try:
            response = session.post(f'{endpoint}/chat/completions', 
                json={
                    'model': 'qwen-max-2025-01-25', 
                    'messages': [{'role': 'user', 'content': 'test'}],
                    'max_tokens': 10
                }, timeout=10)
            
            print(f"  Status: {response.status_code}")
            if response.status_code != 200:
                print(f"  Error: {response.text[:200]}")
                
        except Exception as e:
            print(f"  Exception: {e}")

def test_model_variants():
    """Test different Qwen model variants"""
    
    print("\nTESTING MODEL VARIANTS")
    print("=" * 25)
    
    api_key = os.getenv('QWEN_API_KEY')
    base_url = os.getenv('QWEN_BASE_URL', 'https://dashscope-intl.aliyuncs.com/compatible-mode/v1')
    
    if not api_key:
        return
    
    models = [
        'qwen-max-2025-01-25',
        'qwen-max',
        'qwen-plus',
        'qwen-turbo'
    ]
    
    session = requests.Session()
    session.headers.update({
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    })
    
    for model in models:
        print(f"\nTesting model: {model}")
        
        try:
            response = session.post(f'{base_url}/chat/completions', 
                json={
                    'model': model, 
                    'messages': [{'role': 'user', 'content': 'Hi'}],
                    'max_tokens': 5
                }, timeout=10)
            
            print(f"  Status: {response.status_code}")
            if response.status_code == 200:
                print(f"  SUCCESS: Model {model} works!")
            else:
                print(f"  ERROR: {response.text[:100]}")
                
        except Exception as e:
            print(f"  Exception: {e}")

if __name__ == "__main__":
    success = test_qwen_api()
    
    if not success:
        test_alternative_endpoints()
        test_model_variants()
    
    print("\n" + "=" * 40)
    print("Test complete. Check results above.")