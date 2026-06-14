import os
import json

from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

from backend.agents.system_prompt import (
    SYSTEM_PROMPT
)


client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2024-12-01-preview",
    azure_endpoint=os.getenv(
        "AZURE_OPENAI_ENDPOINT"
    )
)


def call_foundry_agent(data):

    response = client.chat.completions.create(

        model="gpt-4.1-mini",

        messages=[

            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },

            {
                "role": "user",
                "content": json.dumps(
                    data,
                    indent=2
                )
            }
        ],

        temperature=0.2
    )

    return (
        response
        .choices[0]
        .message
        .content
    )