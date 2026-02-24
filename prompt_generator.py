import requests

def generate_image_prompts(scenes):
    url = "http://localhost:11434/api/generate"

    prompt = f"""
Convert the following scenes into exactly 5 image prompts.

Rules:
- One line per scene
- Each line must be a single short sentence
- No bullet points
- No headings
- No explanations
- Style: cinematic 3D, realistic, dramatic lighting, ultra detailed

Scenes:
{scenes}

Output format example:
1. 3D cinematic render of a person sleeping, dramatic lighting
2. 3D animation of brain activity, glowing neurons
3. ...
"""

    data = {
        "model": "llama3",   # or llama3 if you are still using it
        "prompt": prompt,
        "stream": False
    }

    print("Generating image prompts...")
    response = requests.post(url, json=data)

    if response.status_code == 200:
        result = response.json()
        return result["response"]
    else:
        print("Error:", response.text)
        return None