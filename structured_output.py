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
        ## For Streaming Output
        # stream=True,
        # stream_options={
        #     "include_usage": True
        # }
    )
    ## Printing the output in Streaming Mode
    # final_usage = None
    # for chunk in response:
    #     if chunk.choices:
    #         content = chunk.choices[0].delta.content
    #         if content is not None:
    #             print(content, end="", flush=True)
    #     if chunk.usage is not None:
    #         final_usage = chunk.usage



    ## For Non Streaming Output
    # The first line prints ONLY the content of the model's answer (the JSON solution as a string).
    print(response.choices[0].message.content)
    # The second line prints the ENTIRE response object from the OpenAI API,
    # which includes metadata such as model information, token usage, and more,
    # in addition to the content itself.
    print(response)



    ### For Streaming Output
    # if final_usage is not None:
    #     print(final_usage.prompt_tokens)
    #     print(final_usage.completion_tokens)
    #     print(final_usage.total_tokens)

    #### For Non Streaming Output
    print(response.usage.prompt_tokens)
    print(response.usage.completion_tokens)
    print(response.usage.total_tokens)

question = "What is the square root of 16?"
maths_teacher(question)
