from google import genai
from agent_system.config import GOOGLE_API_KEY, LLM_MODEL

def get_client():
    if not GOOGLE_API_KEY:
        raise RuntimeError("GOOGLE_API_KEY is missing. Check your .env file.")
    return genai.Client(api_key=GOOGLE_API_KEY)

def generate_response(prompt, system_instruction=None):
    client = get_client()
    contents = prompt
    if system_instruction:
        contents = system_instruction + "\n\n" + prompt

    response = client.models.generate_content(
        model=LLM_MODEL,
        contents=contents
    )
    return response.text or ""
