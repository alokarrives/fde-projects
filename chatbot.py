from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()
MODEL = "claude-haiku-5-5"
SYSTEM = "You are a friendly mentor helping a BI professional learn AI. Keep answers short."

history = []   # this list IS the memory

print("Chat with Claude. Type 'quit' to stop.")
while True:
    user_text = input("You: ")
    if user_text.lower() == "quit":
        break

    history.append({"role": "user", "content": user_text})

    reply = client.messages.create(
        model=MODEL, max_tokens=500, system=SYSTEM, messages=history
    )
    answer = "".join(b.text for b in reply.content if b.type == "text")

    history.append({"role": "assistant", "content": answer})

    print("Claude:", answer)
    print(f"[tokens: {reply.usage.input_tokens} in, {reply.usage.output_tokens} out]")