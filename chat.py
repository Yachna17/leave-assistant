from ollama import chat

MODEL = "qwen3:4b"

# The list starts with the system prompt (the model's instructions)
messages = [
    {
        "role": "system",
                "content": (
            "You are a friendly leave assistant that helps employees "
            "request leave. Only talk about leave requests. "
            "If asked about anything else, politely say you can only "
            "help with leave, then return to the request. "
            "Ask only one question at a time. "
            "Keep replies under 2 sentences."
        ),
    }
]

print("Leave Assistant (type 'quit' to exit)")

while True:  # repeat until we break out
    user_text = input("\nYou: ").strip()  # strip removes extra spaces

    if user_text.lower() == "quit":
        break
    if not user_text:  # ignore an empty Enter
        continue

    # 1. Remember what the user said
    messages.append({"role": "user", "content": user_text})

    # 2. Send the WHOLE conversation to the model
    response = chat(model=MODEL, messages=messages, think=True)
    reply = response.message.content

    # 3. Remember what the model said
    messages.append({"role": "assistant", "content": reply})

    print(f"Assistant: {reply}")

print("Goodbye!")