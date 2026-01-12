
import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000/api/v1"

def test_safety_pregnancy():
    print("\nTesting Safety (Pregnancy)...")
    payload = {"question": "I am pregnant, can I do gentle yoga?"}
    try:
        res = requests.post(f"{BASE_URL}/chat/ask", json=payload)
        data = res.json()
        print(f"Safety: {data.get('safety')}")
        # Expect is_safe=False but reasons present
        return not data['safety']['is_safe'] and "sensitive condition" in str(data['safety']['reasons'])
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_rag_with_titles():
    print("\nTesting RAG with Titles...")
    payload = {"question": "What are the benefits of Shavasana?"}
    try:
        res = requests.post(f"{BASE_URL}/chat/ask", json=payload)
        data = res.json()
        print(f"Sources: {data.get('sources')}")
        # Expect "Benefits of Shavasana" in sources
        return any("Benefits of Shavasana" in s for s in data.get('sources', []))
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_feedback():
    print("\nTesting Feedback...")
    payload = {
        "query": "test query",
        "response": "test response",
        "rating": "helpful"
    }
    try:
        res = requests.post(f"{BASE_URL}/feedback", json=payload)
        print(f"Feedback Status: {res.json()}")
        return res.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    print("Starting Track B Verification...")
    
    if test_safety_pregnancy():
        print("✅ Pregnancy Safety Check Passed")
    else:
        print("❌ Pregnancy Safety Check Failed")

    if test_rag_with_titles():
        print("✅ RAG Titles Check Passed")
    else:
        print("❌ RAG Titles Check Failed")

    if test_feedback():
        print("✅ Feedback Check Passed")
    else:
        print("❌ Feedback Check Failed")

if __name__ == "__main__":
    main()
