import requests

def generate_script():
    url = "http://localhost:11434/api/generate"

    prompt = """
    Give one viral science topic like Zack D Films.
    Then write a short 30-second script in simple, engaging sentences.
    """

    data = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    try:
        print("Sending request to Ollama...")
        response = requests.post(url, json=data)

        if response.status_code == 200:
            result = response.json()
            print("Response received from Ollama\n")
            return result["response"]
        else:
            print("Error:", response.text)
            return None

    except Exception as e:
        print("Connection error:", e)
        return None