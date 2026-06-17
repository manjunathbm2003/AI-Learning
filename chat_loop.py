import json
from textwrap import dedent
from openai import OpenAI

MODEL = "phi3.5:latest"

# Ollama exposes an OpenAI-compatible API at localhost:11434
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # required by the client, ignored by Ollama
)

math_tutor_prompt = '''
    You are a helpful math tutor. You will be provided with a math problem,
    and your goal will be to output a step by step solution, along with a final answer.
    For each step, just provide the output as an equation use the explanation field to detail the reasoning.
    Respond with valid JSON only.
'''

def maths_teacher(question):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": dedent(math_tutor_prompt)},
            {"role": "user", "content": question}
        ],
        response_format={
            "type": "json_object"
        },
        temperature=0,
        stream=True,
    )
    for chunk in response:
        if chunk.choices:
            content = chunk.choices[0].delta.content
            if content is not None or content == "":
                print(content, end="", flush=True)
    print()

def chat_loop():
    while True:
        print("\nMaths Tutor: ", end="", flush=True)
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Goodbye!")
            break
        if not user_input:
            continue
        maths_teacher(user_input)

chat_loop()
