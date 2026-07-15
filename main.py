import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from call_function import available_functions, call_function
import json

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

messages = [
    {"role":"system", "content": system_prompt},
    {"role":"user", "content": args.user_prompt},
]

for i in range(20):
    print(f'Round: {i}')

    response = client.chat.completions.create(
        model="openrouter/free",
        #model="openai/gpt-oss-20b:free",
        messages=messages,
        tools=available_functions,
    )

    if args.verbose == True:
        print(f'User prompt: {args.user_prompt}\nPrompt tokens: {response.usage.prompt_tokens}\nResponse tokens: {response.usage.response_tokens}\n')

    messages.append(response.choices[0].message)

    if response.choices[0].message.tool_calls:
        for tool_call in response.choices[0].message.tool_calls:
            result=call_function(tool_call, args.verbose)

            if args.verbose:
                print(f"-> {result['content']}")
            messages.append(result)

    else: 
        print(response.choices[0].message.content)
        break

print(messages)
