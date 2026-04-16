import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")
MAX_HISTORY_TURNS = 20  # keep last N user+assistant pairs to avoid hitting context limits

SYSTEM_PROMPT = {"role": "system", "content": "You are a helpful assistant."}


def build_client() -> OpenAI:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError("OPENAI_API_KEY is not set. Add it to your .env file.")
    return OpenAI(api_key=api_key)


def clear_screen() -> None:
    os.system('cls' if os.name == 'nt' else 'clear')


def show_history(messages: list, keyword: str | None = None) -> None:
    print("\n Chat History:")
    for msg in messages:
        if msg["role"] in ("user", "assistant"):
            if keyword is None or keyword.lower() in msg["content"].lower():
                role = "You" if msg["role"] == "user" else "Assistant"
                print(f"{role}: {msg['content']}")
    print()


def trim_history(messages: list) -> list:
    # Always keep system prompt; trim oldest pairs when over limit
    system = [m for m in messages if m["role"] == "system"]
    conversation = [m for m in messages if m["role"] != "system"]
    if len(conversation) > MAX_HISTORY_TURNS * 2:
        conversation = conversation[-(MAX_HISTORY_TURNS * 2):]
    return system + conversation


def stream_response(client: OpenAI, messages: list) -> str:
    print("Assistant: ", end="", flush=True)
    reply_parts = []
    stream = client.chat.completions.create(model=MODEL, messages=messages, stream=True)
    for chunk in stream:
        token = chunk.choices[0].delta.content or ""
        print(token, end="", flush=True)
        reply_parts.append(token)
    print("\n")
    return "".join(reply_parts)


def print_instructions() -> None:
    print("AI Chat Assistant")
    print("Commands:")
    print("  'clear'            → Reset conversation and clear the screen")
    print("  'exit'             → End the chat")
    print("  'history'          → View full chat history")
    print("  'history <keyword> → Search chat history by keyword")
    print("=" * 42 + "  Start Chat Below  " + "=" * 42 + "\n")


def main() -> None:
    client = build_client()
    messages = [SYSTEM_PROMPT.copy()]
    print_instructions()

    while True:
        message = input("You: ").strip()

        if message.lower() == "exit":
            print("Exiting chat. Goodbye!")
            break

        elif message.lower() == "clear":
            clear_screen()
            messages = [SYSTEM_PROMPT.copy()]
            print("AI Chat Assistant")
            print("Conversation restarted.\n")
            continue

        elif message.lower().startswith("history"):
            parts = message.split(" ", 1)
            keyword = parts[1] if len(parts) > 1 else None
            show_history(messages, keyword)
            continue

        if not message:
            continue

        messages.append({"role": "user", "content": message})
        messages = trim_history(messages)

        try:
            reply = stream_response(client, messages)
        except Exception as e:
            print(f"Error: {e}\n")
            messages.pop()  # remove the failed user message
            continue

        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
