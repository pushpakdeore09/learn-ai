# learn-ai

A small command-line chat assistant. It talks to an OpenAI-compatible API and can call tools for the current time, a city's weather, and the user's city.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
BASE_URL=https://your-api-host/v1
API_KEY=your-api-key
MODEL=your-model-name
MAX_TOOL_ROUNDS=2
DEBUG=True
```

`DEBUG=True` prints tool-call logs. Set it to anything else to hide them.

## Run

```bash
python ai_assistant.py
```

Type a message and press Enter. Type `quit`, `exit`, or `bye` to stop.

## Tools

| Tool | What it does |
| --- | --- |
| `get_current_time` | Returns the local date and time |
| `get_city_weather` | Looks up the current weather for a city via wttr.in |
| `get_user_city` | Returns the user's city (hardcoded to Pune) |
