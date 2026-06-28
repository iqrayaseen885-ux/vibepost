import json

import ollama

from services.prompts import SYSTEM_PROMPT

MODEL = "llama3.2:latest"


def generate_post(user_text: str):
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ],
    )

    content = response["message"]["content"]

    try:
        data = json.loads(content)
    except Exception:
        data = {
            "vibe": "unknown",
            "caption": content,
            "hashtags": [],
            "style": "",
            "image_prompt": "",
            "reel_idea": "",
            "char_count": len(content),
        }

    return data
