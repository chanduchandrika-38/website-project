# Project 1: Study Buddy Chatbot (terminal version)
# Uses: Python + Groq API (free) + python-dotenv

import os
from dotenv import load_dotenv
from groq import Groq

# 1. Load the secret API key from the .env file
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("API key not found! Create a .env file and add: GROQ_API_KEY=your_key_here")
    raise SystemExit

client = Groq(api_key=api_key)

# 2. Choose the AI model (if you get a "model not found" error,
#    copy a current model name from https://console.groq.com/docs/models)
MODEL = "openai/gpt-oss-120b"

# 3. Personalize the bot
name = input("What is your name? ")
topic = input("What topic do you want to learn? ")

# 4. The SYSTEM PROMPT tells the AI who it is (Role + Context + Format)
system_prompt = f"""You are Study Buddy, a friendly tutor for beginners.
The student's name is {name}. They want to learn: {topic}.
Explain in simple English with one small example.
Keep every answer under 120 words."""

# 5. MEMORY: the messages list stores the whole chat
messages = [{"role": "system", "content": system_prompt}]

print(f"\nHi {name}! I am Study Buddy. Ask me anything about {topic}.")
print("Type 'exit' to stop.\n")

# 6. The chat LOOP
while True:
    question = input("You: ")
    if question.strip().lower() in ("exit", "quit"):
        print("Buddy: Bye! Keep learning!")
        break
    if not question.strip():
        continue

    messages.append({"role": "user", "content": question})

    try:
        response = client.chat.completions.create(model=MODEL, messages=messages)
        answer = response.choices[0].message.content
    except Exception as error:
        print("Oops, something went wrong:", error)
        messages.pop()          # remove the question that failed
        continue

    print("Buddy:", answer, "\n")
    messages.append({"role": "assistant", "content": answer})

    # 7. Keep only the system prompt + last 10 messages (the "desk" is small!)
    messages = [messages[0]] + messages[1:][-10:]
