from composio import Composio
composio = Composio(
  api_key="ak_YhyJ9qlwB6fo7cvurBe6",
)

import requests
import json

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": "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",  # Replace with your OpenRouter API key
    "Content-Type": "application/json",
}

data = {
    "model": "gpt-4o-mini",  # or any other model you use
    "messages": [
        {"role": "user", "content": "What's the weather in London?"}
    ],
    "tools": [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Get current weather info for a city",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "location": {"type": "string"}
                    },
                    "required": ["location"]
                }
            }
        }
    ],
    "tool_choice": {
        "type": "function",
        "function": {"name": "get_weather"}
    }
}

response = requests.post(url, headers=headers, data=json.dumps(data))
print(response.json())
