import requests
import time

url = "http://localhost:8000/generate"
payload = {
    "prompt": "Hello, are you working?",
    "system_prompt": "You are a helpful assistant.",
    "max_new_tokens": 50,
    "session_id": "debug_session"
}

print(f"Sending request to {url}...")
start_time = time.time()
try:
    response = requests.post(url, json=payload, timeout=30)
    end_time = time.time()
    print(f"Response received in {end_time - start_time:.2f} seconds")
    print("Status Code:", response.status_code)
    try:
        print("Response JSON:", response.json())
    except:
        print("Response Text:", response.text)
except Exception as e:
    print(f"Error: {e}")
