import requests
import json

url = "http://localhost:1234/v1/chat/completions"

data = {
    "model": "llama-3.2-3b-instruct",
    "messages": [
        {"role": "user", "content": "Say 'Hi'!"}
    ],
    "max_tokens": 10,
    "temperature": 0.1
}

print("Sending request to local model... please wait.")
response = requests.post(url, json=data)

if response.status_code == 200:
    print("Response received:")
    print(response.json()['choices'][0]['message']['content'])
else:
    print(f"Error: {response.status_code}")