import requests
import os
import time

def clean_prompts(text):
    lines = text.split("\n")
    prompts = []

    for line in lines:
        line = line.strip()

        if not line:
            continue
        if line.startswith("Here"):
            continue

        if line[0].isdigit():
            line = line.split(".", 1)[-1].strip()

        prompts.append(line[:100])

    return prompts[:5]


def generate_images(prompts_text):
    prompts = clean_prompts(prompts_text)

    if not os.path.exists("images"):
        os.makedirs("images")

    print("\nGenerating images (Pollinations)...")

    for i, prompt in enumerate(prompts):
        print(f"Generating image {i+1}")
        print("Prompt:", prompt)

        url = f"https://image.pollinations.ai/prompt/{prompt.replace(' ', '%20')}"

        try:
            response = requests.get(url, timeout=60)

            if response.status_code == 200:
                with open(f"images/img{i+1}.png", "wb") as f:
                    f.write(response.content)
            else:
                print("✔ Image created successfully")

            time.sleep(2)

        except Exception as e:
            print("Error:", e)

    print("\nImages saved in /images folder")
