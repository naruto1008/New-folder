
import requests
import json

API_URL = "http://localhost:8000"

def test_clear_history():
    print("Testing Clear History Endpoint...")

    # 1. Insert a dummy message (via generate, or we can assume there is history)
    # Let's just check history first
    response = requests.get(f"{API_URL}/history")
    history = response.json()
    print(f"Current history count: {len(history)}")

    if len(history) == 0:
        print("History is empty. Sending a message to populate it...")
        requests.post(f"{API_URL}/generate", json={"prompt": "test message for clear history"})
        # Wait a bit or check history again
        response = requests.get(f"{API_URL}/history")
        history = response.json()
        print(f"History count after insert: {len(history)}")

    # 2. Call DELETE
    print("Sending DELETE request...")
    response = requests.delete(f"{API_URL}/history")
    print(f"Delete response: {response.status_code} - {response.json()}")

    # 3. Verify empty
    response = requests.get(f"{API_URL}/history")
    history = response.json()
    print(f"History count after delete: {len(history)}")

    if len(history) == 0:
        print("SUCCESS: History cleared.")
    else:
        print("FAILURE: History not cleared.")

if __name__ == "__main__":
    test_clear_history()
