import requests

def generate_scenes(script):
    url = "http://localhost:11434/api/generate"

    prompt = f"""
    Convert the following script into 5 short visual scenes for a short video.
    Each scene should describe what is visible on screen.

    Script:
    {script}
    """

    data = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    try:
        print("Generating scenes...")
        response = requests.post(url, json=data)

        if response.status_code == 200:
            result = response.json()
            return result["response"]
        else:
            print("Error:", response.text)
            return None

    except Exception as e:
        print("Connection error:", e)
        return None