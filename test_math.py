
import requests
import json

API_URL = "http://localhost:8000/generate"

def test_math():
    questions = [
        "What is the derivative of sin(x)?",
        "Find the integral of 2x dx.",
        "What is the formula for Kinetic Energy?",
        "Solve the derivative of 3x^2."
    ]

    for q in questions:
        print(f"Question: {q}")
        try:
            response = requests.post(API_URL, json={
                "prompt": q,
                "max_new_tokens": 64,
                "temperature": 0.1 # Low temp for factual answers
            })
            if response.status_code == 200:
                print(f"Answer: {response.json()['generated_text']}")
            else:
                print(f"Error: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"Request failed: {e}")
        print("-" * 30)

if __name__ == "__main__":
    test_math()
