#!/usr/bin/python3
from tools.basic_tools import get_current_time
from tools.websearch import search_web
from orchestrator.orchestrator import Agent

agent = Agent()

agent.register_tool(
    name="search_web",
    description=(
        "Search the internet for information. "
        "Use this tool when you need current information, "
        "documentation, news, or facts from the web."
    ),
    func=search_web,
    parameters={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "What to search for"
            },
            "max_results": {
                "type": "integer",
                "description": "Number of results (1-20)",
                "default": 5
            },
            "country": {
                "type": "string",
                "description": "Two-letter country code",
                "default": "FR"
            },
            "search_lang": {
                "type": "string",
                "description": "Search language",
                "default": "fr"
            },
            "freshness": {
                "type": "string",
                "enum": ["pd", "pw", "pm", "py"],
                "description": "Optional search freshness filter"
            }
        },
        "required": ["query"]
    }
)

agent.register_tool(
    name="find_date",
    description=(
        "Return current date and time"
    ),
    func=get_current_time,
    parameters={
        "type": "object",
        "properties": {},
    }
)


# Interactive loop
print("Local Agent started. Type 'exit' to quit.")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    response = agent.run(user_input)

    print("\nAgent:", response)