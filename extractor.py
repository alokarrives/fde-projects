import json
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()
MODEL = "claude-haiku-5-5"

SYSTEM = """You extract details from messy dashboard request emails.
Reply with ONLY a JSON object, no extra words, with exactly these keys:
- requester: string or null
- dashboard_name: string or null
- metrics: list of strings
- deadline: string or null
- priority: one of "high", "medium", "low"
If something is not mentioned, use null (or [] for metrics). Never guess."""

REQUIRED = ["requester", "dashboard_name", "metrics", "deadline", "priority"]

def extract(text):
    reply = client.messages.create(
        model=MODEL, max_tokens=1000, system=SYSTEM,
        messages=[{"role": "user", "content": text}],
    )
    raw = "".join(b.text for b in reply.content if b.type == "text").strip()
    raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()

    data = json.loads(raw)                       # text -> Python dictionary
    missing = [k for k in REQUIRED if k not in data]
    if missing:
        raise ValueError(f"Missing keys: {missing}")
    if data["priority"] not in ("high", "medium", "low"):
        raise ValueError(f"Bad priority: {data['priority']}")
    return data

emails = [
    "Hi team, Priya here. Need a monthly sales dashboard showing revenue, margin and "
    "region split before 28 Dec. Pretty urgent as the review is next week.",
    "Can someone build something for the ops folks? Whenever you get time.",
    "Rahul: please add churn rate and NPS to the Customer Health view by Friday, top priority!!",
]

results = []
for email in emails:
    try:
        data = extract(email)
        results.append(data)
        print(json.dumps(data, indent=2))
    except Exception as e:
        print("FAILED:", e)

with open("extracted.json", "w") as f:
    json.dump(results, f, indent=2)
print(f"\nSaved {len(results)} of {len(emails)} to extracted.json")