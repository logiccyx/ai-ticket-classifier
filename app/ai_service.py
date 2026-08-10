import json
import os

from dotenv import load_dotenv
from fastapi import HTTPException
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def classify_ticket(message: str):
    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a support ticket classifier. "
                        "Return ONLY valid JSON with keys: "
                        "category, priority, summary, recommended_action."
                    ),
                },
                {
                    "role": "user",
                    "content": message,
                },
            ],
            response_format={"type": "json_object"},
        )

        return json.loads(response.choices[0].message.content)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"OpenAI Error: {str(e)}",
        )