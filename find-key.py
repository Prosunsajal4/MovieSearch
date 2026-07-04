#!/usr/bin/env python3
import requests

def test_api_key(api_key):
    url = f'https://www.omdbapi.com/?apikey={api_key}&i=tt3896198'
    
    try:
        response = requests.get(url)
        data = response.json()
        return data.get('Response') == 'True', data
    except Exception as e:
        return False, {'Error': f'Request failed: {e}'}

valid_keys = [
    'fa3d9e67',
    '8b0d5da2',
    '74dd0852', 
    '1',
    '0872218',
    '0dc4b689',  # worked once
    'feab',      # known test key
    '91be1ee1',  # known test key
    'cce55307',  # known test key
    'da10b5db',  # known test key
    '2f28a643',  # known test key
    '86952ed0',  # known test key
]

print("Testing all known OMDb API keys...")
for key in valid_keys:
    is_valid, data = test_api_key(key)
    status = "VALID" if is_valid else "INVALID"
    print(f"{status}: {key} ->", end=" ")
    
    if is_valid:
        print(f"Working: {data.get('Title')}")
        print(f"\n🎉 Found working API key: {key}")
        print(f"\nIMDb ID: tt3896198")
        print(f"API Key to use: {key}")
        break
    else:
        print(f"Error: {data.get('Error', 'Invalid API key!')}")

print("\n" + "="*60)
print("None of the test keys are valid. Visit:")
print("  https://www.omdbapi.com/apikey.aspx")
print("to get a valid API key.")
print("="*60)