import os
import requests

NVAPI_KEY = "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"
NVAPI_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
MODEL_NAME = "meta/llama-3.1-70b-instruct"

headers = {
    "Authorization": f"Bearer {NVAPI_KEY}",
    "Content-Type": "application/json",
}

payload = {
    "model": MODEL_NAME,
    "messages": [
        {"role": "user", "content": "Hello, how are you?"}
    ],
    "temperature": 0.5,
    "max_tokens": 512,
}

try:
    response = requests.post(NVAPI_URL, headers=headers, json=payload, timeout=12)
    response.raise_for_status()
    data = response.json()
    print("API Response Successful!")
    print(data['choices'][0]['message']['content'])
except Exception as e:
    print(f"NVAPI Error: {e}")
