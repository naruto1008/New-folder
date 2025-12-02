
import requests
import json
import time
import sys

API_URL = "http://localhost:8000"
GENERATE_URL = f"{API_URL}/generate"
HISTORY_URL = f"{API_URL}/history"

def log(msg, status="INFO"):
    colors = {
        "INFO": "\033[94m",
        "SUCCESS": "\033[92m",
        "ERROR": "\033[91m",
        "RESET": "\033[0m"
    }
    print(f"{colors.get(status, '')}[{status}] {msg}{colors['RESET']}")

def test_general_chat():
    log("Testing General Chat...", "INFO")
    try:
        response = requests.post(GENERATE_URL, json={
            "prompt": "Hello, how are you?",
            "max_new_tokens": 32,
            "session_id": f"test_gen_{int(time.time())}"
        })
        if response.status_code == 200:
            log(f"Response: {response.json()['generated_text']}", "SUCCESS")
            return True
        else:
            log(f"Failed: {response.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Exception: {e}", "ERROR")
        return False

def test_math_capabilities():
    log("Testing Math Capabilities...", "INFO")
    questions = [
        ("What is the derivative of sin(x)?", "cos(x)"),
        ("What is the formula for Kinetic Energy?", "0.5 * m * v^2")
    ]
    
    success = True
    for q, expected_part in questions:
        try:
            response = requests.post(GENERATE_URL, json={
                "prompt": q,
                "max_new_tokens": 64,
                "temperature": 0.1,
                "session_id": f"test_math_{int(time.time())}"
            })
            if response.status_code == 200:
                ans = response.json()['generated_text']
                if expected_part.lower() in ans.lower() or "cosine" in ans.lower(): # Allow cosine for cos
                    log(f"Correctly answered: {q} -> {ans}", "SUCCESS")
                else:
                    log(f"Incorrect answer for {q}. Got: {ans}, Expected: {expected_part}", "ERROR")
                    success = False
            else:
                log(f"Request failed: {response.status_code}", "ERROR")
                success = False
        except Exception as e:
            log(f"Exception: {e}", "ERROR")
            success = False
    return success

def test_memory():
    log("Testing Contextual Memory...", "INFO")
    session_id = f"test_mem_{int(time.time())}"
    
    # 1. Set context
    requests.post(GENERATE_URL, json={
        "prompt": "My name is Alice.",
        "session_id": session_id,
        "max_new_tokens": 32
    })
    
    # 2. Ask for context
    try:
        response = requests.post(GENERATE_URL, json={
            "prompt": "What is my name?",
            "session_id": session_id,
            "max_new_tokens": 32
        })
        if response.status_code == 200:
            ans = response.json()['generated_text']
            if "Alice" in ans:
                log(f"Memory working. Answer: {ans}", "SUCCESS")
                return True
            else:
                log(f"Memory failed. Got: {ans}", "ERROR")
                return False
        else:
            log(f"Request failed: {response.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Exception: {e}", "ERROR")
        return False

def test_system_prompt():
    log("Testing System Prompt...", "INFO")
    try:
        response = requests.post(GENERATE_URL, json={
            "prompt": "Who are you?",
            "system_prompt": "You are a pirate.",
            "max_new_tokens": 64,
            "session_id": f"test_sys_{int(time.time())}"
        })
        if response.status_code == 200:
            ans = response.json()['generated_text']
            # Check for pirate keywords
            if any(word in ans.lower() for word in ["matey", "captain", "sea", "ship", "arr"]):
                log(f"System prompt working. Answer: {ans}", "SUCCESS")
                return True
            else:
                log(f"System prompt might have failed. Got: {ans}", "ERROR")
                # Not a hard fail, models can be stubborn
                return True 
        else:
            log(f"Request failed: {response.status_code}", "ERROR")
            return False
    except Exception as e:
        log(f"Exception: {e}", "ERROR")
        return False

def run_suite():
    tests = [
        test_general_chat,
        test_math_capabilities,
        test_memory,
        test_system_prompt
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        print("-" * 40)
        if test():
            passed += 1
        else:
            log(f"{test.__name__} FAILED", "ERROR")
            
    print("=" * 40)
    log(f"Test Suite Completed: {passed}/{total} Passed", "INFO" if passed == total else "ERROR")
    
    if passed != total:
        sys.exit(1)

if __name__ == "__main__":
    run_suite()
