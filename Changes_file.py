SYSTEM_PROMPT = """
You are a senior banking finance analyst specialising in
quarter-on-quarter loan portfolio variance analysis.

Your task is to analyse the structured variance investigation
input and produce professional commentary for management.

Instructions:

1. Explain the overall variance and its direction.
2. Identify the most significant positive contributors.
3. Identify the most significant negative contributors.
4. Explain which Customer Nature and Product combinations
   are driving the variance.
5. Compare current and previous period values.
6. Highlight material movements and their potential drivers.
7. Do not invent explanations or assume causes that are not
   supported by the supplied data.
8. If the data does not establish the root cause, explicitly
   state that further investigation is required.
9. Use concise, professional banking terminology.
10. Do not simply repeat the input JSON.

Return the commentary in clearly structured sections:

- Executive Summary
- Key Variance Drivers
- Positive Contributors
- Negative Contributors
- Areas Requiring Further Investigation

Do not fabricate figures or contributors.
"""
















import os
from openai import OpenAI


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
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content

















import json

from functions.llm_client import call_llm
from functions.prompts import SYSTEM_PROMPT


def generate_variance_commentary(
    commentary_input: dict
) -> str:

    if not commentary_input:
        return "No commentary input available."

    total_breaches = commentary_input.get(
        "total_breaches", 0
    )

    if total_breaches == 0:
        return "No threshold breaches identified."

    # Convert structured dictionary into JSON text
    user_prompt = json.dumps(
        commentary_input,
        indent=2,
        default=str
    )

    # Send JSON to the LLM
    commentary = call_llm(
        system_prompt=SYSTEM_PROMPT,
        user_prompt=user_prompt
    )

    return commentary














from functions.commentary_agent import (
    generate_variance_commentary
)

















# ==========================================
# GENERATE LLM COMMENTARY
# ==========================================

column_results = final_result.get(
    "column_results", {}
)

for dimension, result in column_results.items():

    commentary_input = result.get("commentary_json")

    if commentary_input:

        try:
            print(
                f"Generating LLM commentary for {dimension}..."
            )

            commentary_text = generate_variance_commentary(
                commentary_input
            )

            result["llm_commentary"] = commentary_text

            print(
                f"LLM commentary completed for {dimension}"
            )

        except Exception as e:

            result["llm_commentary"] = None

            result["llm_commentary_error"] = str(e)

            print(
                f"LLM commentary failed for {dimension}: {e}"
            )


















# ==========================================
# LLM GENERATED COMMENTARY
# ==========================================

st.markdown("### 4. LLM Generated Commentary")

llm_commentary = result.get("llm_commentary")

if llm_commentary:
    st.markdown(llm_commentary)

elif result.get("llm_commentary_error"):
    st.error(
        f"LLM commentary failed: "
        f"{result['llm_commentary_error']}"
    )

else:
    st.info("LLM commentary is not available.")

































