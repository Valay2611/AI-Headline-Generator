import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompt import SYSTEM_PROMPT

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


def generate_headlines(content):

    if not API_KEY:
        raise ValueError("Gemini API key not found. Check your .env file.")

    client = genai.Client(api_key=API_KEY)

    schema = {
        "type": "ARRAY",
        "items": {
            "type": "OBJECT",
            "properties": {
                "headline": {"type": "STRING"},
                "clarity_score": {"type": "INTEGER"}
            },
            "required": ["headline", "clarity_score"]
        }
    }

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=f"Generate headlines for this content:\n\n{content}",
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
                response_schema=schema,
                temperature=0.7,
                max_output_tokens=2000
            )
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        results = json.loads(response.text)

        if not isinstance(results, list) or len(results) != 10:
            raise ValueError("AI did not generate exactly 10 headlines.")

        seen = set()

        for item in results:
            headline = item.get("headline")
            score = item.get("clarity_score")

            if not isinstance(headline, str) or not headline.strip():
                raise ValueError("Invalid headline received.")

            if type(score) is not int or not 1 <= score <= 10:
                raise ValueError("Invalid clarity score received.")

            normalized = headline.strip().lower()

            if normalized in seen:
                raise ValueError("Duplicate headlines received.")

            seen.add(normalized)
            item["headline"] = headline.strip()

        results.sort(
            key=lambda x: x["clarity_score"],
            reverse=True
        )

        return results

    finally:
        client.close()
