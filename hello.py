from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()               # reads the key from .env
client = Anthropic()        # picks up ANTHROPIC_API_KEY automatically

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=200,
    messages=[{"role": "user", "content": "Explain RAG in two simple sentences."}],
)

print(response.content[0].text)
print("Tokens used:", response.usage.input_tokens, "in,", response.usage.output_tokens, "out")
print(response.stop_reason)
