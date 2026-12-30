from google import genai
from models import MailResult

SYSTEM_PROMPT = """
TODO
"""

client = genai.Client()

def classify(mail: str) -> MailResult:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=mail,
        config={
            "system_instruction": SYSTEM_PROMPT,
            "response_format": {
                "text": {
                    "mime_type": "application/json",
                    "schema": MailResult.model_json_schema(),
                }
            },
        },
    )
    print(response.usage_metadata)
    return MailResult.model_validate_json(response.text)

print(classify("Buty z zamówienia się zepsuły i chcę oddać."))