import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key == None:
    raise RuntimeError('The module is not there! check and try again')


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)
parser = argparse.ArgumentParser(description="theCHatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

# Now we can access `args.user_prompt`

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]

response = client.chat.completions.create(
    model="openrouter/free",
    
    messages=messages,
)
if response.usage != None:
    promot_num =response.usage.prompt_tokens
    custom_num =response.usage.completion_tokens
    user_mess = args.user_prompt
    
else:
    raise RuntimeError('the tokens are not there,')

def main():
    if args.verbose == True:
        print(f"User prompt: {user_mess}" )
        print(f'Prompt tokens: {promot_num} ')
        print(f'Response tokens: {custom_num}')
        print(response.choices[0].message.content)
    else:
        print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
