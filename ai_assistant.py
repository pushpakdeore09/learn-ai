from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP, run_tool
from utilities.utilities import log
import json
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = []

messages.append(
    {
        "role":"system",
        "content":("You are a helpful AI assistant."
                    "Answer general questions such as programming, science, mathematics, advice from your own knowledge"
                    "Use a tool ONLY when it is required"
                    "Keep answers within 100 words"
                )
    }
)

while True:
    prompt = input("You: ")

    if prompt.lower() in ['quit', 'exit', 'bye']:
        break

    messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    for ROUND in range(int(os.getenv("MAX_TOOL_ROUNDS"))):
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS
        )

        msg = response.choices[0].message

        if not msg.tool_calls: break

        log(f"Step {ROUND + 1}: model requested {len(msg.tool_calls)} tool calls")

        messages.append(msg)

        for tool_call in msg.tool_calls:
            result = run_tool(tool_call)
            messages.append({
                "role":"tool",
                "tool_call_id":tool_call.id,
                "content":str(result)
            })
        
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages
        )

        msg = response.choices[0].message
    
    messages.append(msg)

    print("AI:" + (msg.content or ""))