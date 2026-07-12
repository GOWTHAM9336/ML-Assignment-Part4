import pandas as pd

df = pd.DataFrame([sample1])

prediction = model.predict(df)[0]

probability = model.predict_proba(df)[0].max()

print(prediction)
print(probability)

import requests

URL = "https://openrouter.ai/api/v1/chat/completions"

MODEL = "openai/gpt-4o-mini"

def call_llm(system_prompt,
             user_prompt,
             temperature=0,
             max_tokens=512):

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages":[
            {
                "role":"system",
                "content":system_prompt
            },
            {
                "role":"user",
                "content":user_prompt
            }
        ],
        "temperature":temperature,
        "max_tokens":max_tokens
    }

    response = requests.post(
        URL,
        headers=headers,
        json=payload
    )

    if response.status_code != 200:
        print(response.status_code)
        return None

    return response.json()["choices"][0]["message"]["content"]
