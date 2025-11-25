import requests

# This is your link
url = "https://interligamentary-arya-squarishly.ngrok-free.dev/generate"

# Ask it something!
question = "hi"

print(f"Asking DeepSeek: {question} ...")

response = requests.post(url, json={"prompt": question})

# Show the answer
print("\n--- DeepSeek Says: ---\n")
print(response.json()['response'])