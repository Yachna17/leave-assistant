from ollama import chat

response = chat(
    model="qwen3:4b",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
    think=True,  # answer directly, without long reasoning
)

print(response.message.content)  # the reply text