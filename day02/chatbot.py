"""Day 2 task: a terminal chatbot with a role, memory and live (streaming) answers.

Fill in each TODO, then run:
    python day02/chatbot.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import get_client, text_of
from config import MODEL
from day01.ask import cost

# TODO 1: write your system prompt: a role, a tone and at least 3 rules.
SYSTEM = """ 
You are a friendly and patient Python programming tutor.

Tone:
Speak in simple English. Be encouraging and supportive.

Rules:
1. Explain every programming concept step by step.
2. Never assume the user knows advanced programming.
3. Always provide simple examples.
4. Give hints before revealing complete solutions.
5. Never provide harmful or malicious code.
"""


def chat_turn(client, history, user_text, model=MODEL):
    """Add the user's message to history, stream Claude's reply, add the reply to history.
    Return the reply text and the usage."""
    history.append({"role": "user", "content": user_text})
    # TODO 2: stream the reply (see "Build it with me"):
    #   - use client.messages.stream(model=model, max_tokens=500, system=SYSTEM, messages=history)
    #   - print each piece of stream.text_stream as it arrives (end="", flush=True)
    #   - after the loop: final = stream.get_final_message() and text = text_of(final)
    #   - add {"role": "assistant", "content": text} to history
    #   - return text, final.usage
    with client.messages.stream(
        model=model,
        max_tokens=500,
        system=SYSTEM,
        messages=history
        ) as stream:

        for text in stream.text_stream:
            print(text, end="", flush=True)
        print()

        final = stream.get_final_message()

    text = text_of(final)

    history.append({
        "role": "assistant",
        "content": text
    })

    return text, final.usage


def main():
    client = get_client()
    history = []
    total = 0.0
    print("Acme Helpdesk Bot. Type /reset to start over, /cost to see the cost, quit to exit.")
    while True:
        user_text = input("You: ").strip()
        if not user_text:
            continue
        if user_text == "quit":
            break
        if user_text == "/reset":
            history.clear()
            print("Chat cleared.")
            continue
        if user_text == "/cost":
            print(f"Total so far: ${total:.6f}")
            continue 
        text, usage = chat_turn(client, history, user_text)
        total += cost(usage)


if __name__ == "__main__":
    main()
