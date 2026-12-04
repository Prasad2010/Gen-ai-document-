import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_ROOT / ".env")


def get_llm_client():

    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")

    if not api_key:
        raise ValueError("LLM_API_KEY is not configured.")

    if not base_url:
        raise ValueError("LLM_BASE_URL is not configured.")

    client = OpenAI(
        api_key=api_key,
        base_url=base_url
    )

    return client


def call_llm(system_prompt, user_prompt):

    client = get_llm_client()

    response = client.chat.completions.create(
        model=os.getenv("LLM_MODEL", "mistral"),
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content












pip install python-dotenv openai











python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API key loaded:', bool(os.getenv('LLM_API_KEY'))); print('Base URL loaded:', bool(os.getenv('LLM_BASE_URL'))); print('Model loaded:', bool(os.getenv('LLM_MODEL')))"

