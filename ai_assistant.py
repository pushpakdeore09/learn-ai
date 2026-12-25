from openai import OpenAI
from dotenv import load_dotenv
from types import SimpleNamespace
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP, run_tool
from utilities.utilities import log, build_tool_calls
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

def stream_chat(history):
    stream = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=history,
        tools=TOOLS,
        stream=True,
    )

    full_response = ""
    calls = {}
    label_printed = False
    
    try:
        for chunk in stream:
            if not chunk.choices: continue

            delta = chunk.choices[0].delta

            if delta.content:
                if not label_printed:
                    print("AI: ", end="", flush=True)
                    label_printed = True
                print(delta.content, end="", flush=True)
                full_response += delta.content

        for tc in (delta.tool_calls or []):
            obj = calls.setdefault(
                tc.index,
                SimpleNamespace(id=None, function=SimpleNamespace(name="", arguments="")),
            )
            if tc.id:
                obj.id = tc.id
            if tc.function and tc.function.name:
                obj.function.name += tc.function.name
            if tc.function and tc.function.arguments:
                obj.function.arguments += tc.function.arguments
    
    except KeyboardInterrupt:
        print("\n You stopped the chat.")
        calls = {}
    if label_printed: print()

    calls_list = []
    for key in sorted(calls):
        calls_list.append(calls[key])
    return full_response, calls_list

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

    for round in range(int(os.getenv("MAX_TOOL_ROUNDS"))):
        full_response, tool_calls = stream_chat(messages)


        #msg = response.choices[0].message

        if not tool_calls: break

        log(f"Step {round + 1}: model requested {len(tool_calls)} tool calls")

        messages.append(
            {"role":"assistant",
            "content":full_response,
            "tool_calls":build_tool_calls(tool_calls)}
        )

        for tool_call in msg.tool_calls:
            result = run_tool(tool_call)
            messages.append({
                "role":"tool",
                "tool_call_id":tool_call.id,
                "content":str(result)
            })