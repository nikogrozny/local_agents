class ToolRegistry:

    def __init__(self):
        self.tools = {}

    def register(self, name, description, func, parameters):
        self.tools[name] = {
            "description": description,
            "function": func,
            "parameters": parameters
        }

    def execute(self, name, arguments):

        if name not in self.tools:
            return {"error": f"Unknown tool: {name}"}

        try:
            return self.tools[name]["function"](**arguments)

        except Exception as e:
            return {"error": str(e)}

    def get_definitions(self):

        return [
            {
                "type": "function",
                "function": {
                    "name": name,
                    "description": tool["description"],
                    "parameters": tool["parameters"]
                }
            }
            for name, tool in self.tools.items()
        ]
