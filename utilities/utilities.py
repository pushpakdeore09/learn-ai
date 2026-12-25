import os

START_SEQUENCE = "\033[90m"
END_SEQUENCE = "\033[0m"

def log(text):
    if os.getenv("DEBUG") == "True":
        print(f"    {START_SEQUENCE}{text}{END_SEQUENCE}")


def build_tool_calls(tool_calls):
    """
    Converts collected tool calls into dictionary format
    """

    payload = []
    for tool_call in tool_calls:
        tool_call_dict = {
            "id":tool_call.id,
            "type":"function",
            "function":{
                "name":tool_call.function.name,
                "arguments":tool_call.function.arguments
            },
        }
        payload.append(tool_call_dict)
    return payload
