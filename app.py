import os
import json
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-6-luna"


def ask_chatgpt(question):

    try:
        # Send request
        raw = client.responses.with_raw_response.create(
            model=MODEL,
            input=question
        )

        # 1. JSON REQUEST
        request_json = json.loads(
            raw.http_response.request.content
        )

        print("\n========== JSON REQUEST ==========")
        print(json.dumps(request_json, indent=4))

        # 2. JSON RESPONSE
        response_json = json.loads(
            raw.http_response.text
        )

        print("\n========== JSON RESPONSE ==========")
        print(json.dumps(response_json, indent=4))

        # 3. ACTUAL CHATGPT RESPONSE
        response = raw.parse()

        print("\n========== ACTUAL CHATGPT RESPONSE ==========")
        print(response.output_text)

    except Exception as e:
        print(f"\nChatGPT Error: {e}")


while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    if not user_input:
        continue

    ask_chatgpt(user_input)