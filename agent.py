import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import json
from tools import get_customer_id,get_all_orders,get_order_details
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

chat=ChatGroq(api_key=GROQ_API_KEY,model="openai/gpt-oss-120b")
print("get_customer_id schema:", get_customer_id.args_schema.model_json_schema())
chat_with_tools = chat.bind_tools([get_customer_id, get_all_orders, get_order_details])
tools={
    "get_customer_id": get_customer_id,
    "get_all_orders": get_all_orders,
    "get_order_details": get_order_details
}
def groq_agent(prompt):
    while True:
        response = chat_with_tools.invoke(prompt)
        
        # Add assistant message to conversation
        prompt.append({
            "role": "assistant",
            "content": response.content or "",
            "tool_calls": [
                {
                    "id": tc["id"],
                    "type": "function",
                    "function": {
                        "name": tc["name"],
                        "arguments": json.dumps(tc["args"])
                    }
                }
                for tc in response.tool_calls
            ] if response.tool_calls else []
        })
        
        # If no tool calls, return the final response
        if not response.tool_calls:
            return response.content
        
        print("Tool calls:", response.tool_calls)
        
        # Execute each tool call
        for tool_call in response.tool_calls:
            tool_name = tool_call['name']
            tool_args = tool_call['args']
            tool = tools[tool_name]
            tool_result = tool.invoke(tool_args)
            
            # Add tool result to conversation
            prompt.append({
                "role": "tool",
                "tool_call_id": tool_call['id'],
                "name": tool_name,
                "content": str(tool_result)
            })

