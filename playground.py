from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()
MODEL = "claude-haiku-5-5"

def ask(user, system=None, examples=None):
    messages = []
    for q, a in (examples or []):
        messages.append({"role": "user", "content": q})
        messages.append({"role": "assistant", "content": a})
    messages.append({"role": "user", "content": user})

    kwargs = dict(model=MODEL, max_tokens=300, messages=messages)
    if system:
        kwargs["system"] = system
    return client.messages.create(**kwargs).content[0].text

question = "What is a dashboard?"

print("--- 1. No system message ---")
print(ask(question))

print("\n--- 2. System message: role and rules ---")
print(ask(question, system="You are a BI mentor. Answer in exactly 2 short sentences, using a cricket analogy."))

print("\n--- 3. Same prompt, run 3 times (watch the variation) ---")
for _ in range(3):
    print(ask("Give me a name for a sales dashboard."))

print("\n--- 5. Few-shot: classify a support ticket ---")
examples = [
    ("Filter not working on the sales view", "BUG"),
    ("Can you add a region column?", "REQUEST"),
    ("Why did revenue drop in March?", "QUESTION"),
]
print(ask("The dashboard is blank since this morning", system="Reply with only one word: BUG, REQUEST or QUESTION.", examples=examples))