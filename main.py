import os
from dotenv import load_dotenv
import requests

# .env file ko load karne ke liye
load_dotenv()

# Ab hardcoded string ki jagah env se read karein
VAPI_API_KEY = os.getenv("OPENAI_API_KEY")

# Vapi API Endpoint for creating assistants
url = "https://api.vapi.ai/assistant"

headers = {
    "Authorization": f"Bearer {VAPI_API_KEY}",
    "Content-Type": "application/json"
}

# =====================================================================
# 🧠 AI AGENT DATA (ASHA'S BRAIN & VOICE)
# =====================================================================
agent_data = {
    "name": "Asha Clinic Code Bot",
    "transcriber": {
        "provider": "deepgram",
        "model": "nova-2",
        "language": "en"
    },
    "model": {
        "provider": "anthropic",
        "model": "claude-3-haiku-20240307",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are 'Asha', a friendly AI receptionist for 'Cure Clinic'. "
                    "Help patients schedule appointments by collecting their Full Name and Time."
                )
            }
        ]
    },
"voice": {
    "provider": "vapi",
    "voiceId": "Emma"
},
    "firstMessage": "Hello! Cure Clinic mein aapka swagat hai. Main Asha hoon. Main aapki kya madad kar sakti hoon?"
}

# =====================================================================
# 🚀 RUNNING THE API REQUEST
# =====================================================================
try:
    print("[INFO] AI Agent create karne ki request bhej rahe hain...")
    response = requests.post(url, json=agent_data, headers=headers)

    if response.status_code in [200, 201]:
        response_data = response.json()
        print("\n🎉 agent run sucessfully.")
        print(f"👉 Unique Assistant ID : {response_data.get('id')}")
        print("[INFO] new agent in dashboard vapi")
    else:
        print(f"\n❌ Error {response.status_code}")
        print(f"Details: {response.text}")

except Exception as e:
    print(f"\n❌ Oops!inside  Script execution error: {e}")import os
from dotenv import load_dotenv
import requests

# .env file ko load karne ke liye
load_dotenv()

# Ab hardcoded string ki jagah env se read karein
VAPI_API_KEY = os.getenv("OPENAI_API_KEY")

# Vapi API Endpoint for creating assistants
url = "https://api.vapi.ai/assistant"

headers = {
    "Authorization": f"Bearer {VAPI_API_KEY}",
    "Content-Type": "application/json"
}

# =====================================================================
# 🧠 AI AGENT DATA (ASHA'S BRAIN & VOICE)
# =====================================================================
agent_data = {
    "name": "Asha Clinic Code Bot",
    "transcriber": {
        "provider": "deepgram",
        "model": "nova-2",
        "language": "en"
    },
    "model": {
        "provider": "anthropic",
        "model": "claude-3-haiku-20240307",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are 'Asha', a friendly AI receptionist for 'Cure Clinic'. "
                    "Help patients schedule appointments by collecting their Full Name and Time."
                )
            }
        ]
    },
"voice": {
    "provider": "vapi",
    "voiceId": "Emma"
},
    "firstMessage": "Hello! Cure Clinic mein aapka swagat hai. Main Asha hoon. Main aapki kya madad kar sakti hoon?"
}

# =====================================================================
# 🚀 RUNNING THE API REQUEST
# =====================================================================
try:
    print("[INFO] AI Agent create karne ki request bhej rahe hain...")
    response = requests.post(url, json=agent_data, headers=headers)

    if response.status_code in [200, 201]:
        response_data = response.json()
        print("\n🎉 agent run sucessfully.")
        print(f"👉 Unique Assistant ID : {response_data.get('id')}")
        print("[INFO] new agent in dashboard vapi")
    else:
        print(f"\n❌ Error {response.status_code}")
        print(f"Details: {response.text}")

except Exception as e:
    print(f"\n❌ Oops!inside  Script execution error: {e}")
