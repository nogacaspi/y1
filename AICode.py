import os
import random
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
from JSON_Code import load_data, get_tip
from termcolor import colored


load_dotenv(Path(__file__).parent / ".env")

config = load_data("AI_Config.json")

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.getenv("NVIDIA_API_KEY")
)

colors = ["red","green","yellow","blue","magenta","cyan","light_red","light_green","light_yellow","light_blue","light_magenta","light_cyan"]
def ask_ai(question, section="general"):

    print(colored("\nAI Is Thinking....",random.choice(colors)), flush=True)
    print(colored(f"Financial tip: {get_tip(section)}\n",random.choice(colors)), flush=True)
        
    response = client.chat.completions.create(
        model=config["model"],

        messages=[
            {
                "role": "system",
                "content": config["prompts"][section]
            },
            {
                "role": "user",
                "content": question
            }],
        temperature=config["temperature"],
        max_tokens=config["max_tokens"],
        extra_body={"chat_template_kwargs": {"enable_thinking": config["enable_thinking"]}},
        stream=config["stream"])

    answer = ""

    if config["stream"]:
        with response:
            for chunk in response:
                if chunk.choices:
                    content = chunk.choices[0].delta.content

                    if content:
                        print(content, end="", flush=True)
                        answer += content
    else:
        answer = response.choices[0].message.content or ""
        print(answer, end="")

    print()
    return answer


if __name__ == "__main__":
    question = input("Ask AI: ")
    ask_ai(question)