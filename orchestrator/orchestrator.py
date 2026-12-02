import json
import ollama

from typing import Callable, Any


class ToolRegistry:
    """Manages available tools."""

    def __init__(self):
        self.tools = {}

    def register(self, name: str, description: str, func: Callable, parameters: dict):
        self.tools[name] = {
            "description": description,
            "function": func
        }

    def execute(self, name: str, arguments: dict) -> Any:
        if name not in self.tools:
            return f"Unknown tool: {name}"

        try:
            return self.tools[name]["function"](**arguments)
        except Exception as e:
            return f"Tool execution error: {str(e)}"

    def get_definitions(self):
        return [
            {
                "type": "function",
                "function": {
                    "name": name,
                    "description": tool["description"],
                    "parameters": {
                        "type": "object",
                        "properties": {},
                        "additionalProperties": True
                    }
                }
            }
            for name, tool in self.tools.items()
        ]


class Agent:
    """Main agent orchestrator."""

    def __init__(
        self,
        model: str = "gemma4:latest",
        max_iterations: int = 5
    ):
        self.model = model
        self.max_iterations = max_iterations

        self.registry = ToolRegistry()

        self.messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful local AI agent. "
                    "Use available tools when necessary. "
                    "When you have completed the task, "
                    "provide a final answer."
                )
            }
        ]

    def register_tool(self, name, description, func, parameters):
        self.registry.register(name, description, func, parameters)

    def run(self, user_input: str):

        self.messages.append({
            "role": "user",
            "content": user_input
        })

        for iteration in range(self.max_iterations):

            response = ollama.chat(
                model=self.model,
                messages=self.messages,
                tools=self.registry.get_definitions()
            )

            message = response["message"]

            self.messages.append(message)

            # No tool calls: return final response
            if not message.get("tool_calls"):
                return message["content"]

            # Execute requested tools
            for tool_call in message["tool_calls"]:

                name = tool_call["function"]["name"]

                arguments = tool_call["function"]["arguments"]

                print(f"[Agent] Executing tool: {name}")

                result = self.registry.execute(name, arguments)

                self.messages.append({
                    "role": "tool",
                    "name": name,
                    "content": json.dumps(result, default=str)
                })

        return "Maximum agent iterations reached."