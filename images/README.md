# FDE Projects

Small projects from my Forward Deployed Engineer (FDE) learning track, built with the Claude API in Python. I'm coming from 16 years in BI and data visualization.

## Projects

| # | Project | What it teaches |
| --- | --- | --- |
| 1 | `hello.py` | First API call, keeping the key in `.env` |
| 2 | `playground.py` | System message, few-shot examples, varying output |
| 3 | `chatbot.py` | Chat memory: the API remembers nothing, so the code keeps the history |
| 4 | Coming next | Structured JSON extraction |
| 5 | Coming next | Tool calling |

## Project 3: Chatbot with memory

![Chatbot demo](images/chatbot-demo.png)

Key lesson: the model only knows what is sent in each call. When I removed the line that saves the assistant's replies, the bot answered "what number did you just give me?" with a different number, with full confidence. Without the real information in the request, the model makes something up.

## Setup

1. `python3 -m venv .venv` then `source .venv/bin/activate`
2. `pip install anthropic python-dotenv`
3. Create a `.env` file containing `ANTHROPIC_API_KEY=your-key`
4. `python chatbot.py`

The `.env` file is never committed.