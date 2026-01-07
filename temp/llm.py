from openai import OpenAI

client = OpenAI(
    api_key="<dummy>",
    base_url="http://localhost:11434/v1",
)

completion = client.chat.completions.create(
    model="Qwen2.5-Coder-14B", #alias coder
    messages=[
        {"role": "assistant", "content": "1"},
        {"role": "user", "content": "2+3等于多少?"}
    ],
    temperature=0.3,
)

print(completion.choices[0].message.content)
