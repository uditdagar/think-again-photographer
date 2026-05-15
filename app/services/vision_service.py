import base64
import json
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_image(image_bytes, mode):

    base64_image = base64.b64encode(image_bytes).decode("utf-8")

    prompt = f"""
    You are an AI photography critic.

    Roast mode: {mode}

    Behavior rules based on mode:

    1. Savage
    - ruthless but funny
    - meme humor
    - internet style roasting

    2. Friendly
    - light teasing
    - encouraging
    - wholesome

    3. Professional Critic
    - serious photography critique
    - minimal jokes
    - technical feedback

    4. Film Photographer
    - pretentious artistic tone
    - dramatic photography commentary
    - cinematic vocabulary

    Analyze the uploaded image.

    Return STRICT JSON ONLY in this format:

    {{
    "roast": "",
    "technical_feedback": [],
    "improvements": [],
    "photographer_comparison": "",
    "final_verdict": "",
    "scores": {{
        "composition": 0,
        "lighting": 0,
        "creativity": 0,
        "storytelling": 0
    }}
    }}

    Important:
    - roast should sound human
    - avoid robotic wording
    - keep roast concise
    - do not include markdown
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": prompt
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ]
    )

    content = response.choices[0].message.content

    return json.loads(content)