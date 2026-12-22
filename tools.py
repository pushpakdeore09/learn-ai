from datetime import datetime
from utilities.utilities import log
import requests
import json

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_city_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text

def get_user_city():
    return "Pune"

TOOLS = [
    {
        "type":"function",
        "function":{
            "name":"get_current_time",
            "description":"Returns the current date and time as a formatted string.",
            "parameters":{ "type":"object","properties":{}},
        }
    },
    {
        "type":"function",
        "function":{
            "name":"get_city_weather",
            "descripion":"Return the current weather of given city.",
            "parameters":{
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string",
                        "description":"Name of the city"
                    }
                },
                "required":["city"]
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name":"get_user_city",
            "description":"Returns the city of the user",
            "parameters":{ "type":"object","properties":{}},
        }
    },
]

def run_tool(tool_call):
    function_name = tool_call.function.name
    function_args = {}
        try:
            function_args = json.loads(tool_call.function.arguments or "{}")
            log(f"{function_name}({function_args})")
            func = FUNCTION_NAME_TO_FUNCTION_MAP[function_name]
            result = func(**function_args)
        except Exception as e:
            result = f"Error while calling tool {function_name}: {e}"

        log(f"  {result}")
        return result
    
FUNCTION_NAME_TO_FUNCTION_MAP = {
    "get_current_time":get_current_time,
    "get_city_weather":get_city_weather,
    "get_user_city":get_user_city
}