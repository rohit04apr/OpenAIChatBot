# OpenAI Chat Bot

A simple terminal-based conversational AI assistant powered by OpenAI's GPT-4o model. Supports multi-turn conversations with built-in commands for history and session management.

![Chat Bot Output](output.png)

## Features

- Multi-turn conversation with persistent message context
- Powered by `gpt-4o` via the OpenAI API
- Built-in terminal commands: `clear`, `exit`, `history`
- Keyword search within chat history
- Cross-platform screen clearing (Windows & Unix)
- Streaming responses for faster perceived output
- Automatic context trimming after 20 conversation turns

## Prerequisites

- Python 3.8+
- An [OpenAI API key](https://platform.openai.com/api-keys)

## Installation

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd OpenAIChatBot
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   OPENAI_MODEL=gpt-4o          # optional, defaults to gpt-4o
   ```

## Usage

```bash
python chatbot.py
```

### Commands

| Command             | Description                                      |
|---------------------|--------------------------------------------------|
| `exit`              | End the chat session                             |
| `clear`             | Reset conversation history and clear the screen  |
| `history`           | Display the full chat history                    |
| `history <keyword>` | Search chat history for a specific keyword       |

## Run as a Binary (Executable)

You can package the chatbot into a standalone binary using [PyInstaller](https://pyinstaller.org/) — no Python installation required on the target machine.

### 1. Install PyInstaller

```bash
pip install pyinstaller
```

### 2. Build the binary

```bash
pyinstaller --onefile chatbot.py
```

This creates a single executable at `dist/chatbot` (macOS/Linux) or `dist/chatbot.exe` (Windows).

### 3. Set up your `.env` file

The binary reads `OPENAI_API_KEY` from a `.env` file in the **same directory as the executable**:

```
dist/
├── chatbot          # or chatbot.exe on Windows
└── .env             # place your .env here
```

### 4. Run the binary

**macOS / Linux:**
```bash
cd dist
./chatbot
```

**Windows:**
```cmd
cd dist
chatbot.exe
```

> **Note:** You can also set `OPENAI_API_KEY` as a system environment variable instead of using a `.env` file, and the binary will pick it up automatically.

## Project Structure

```
OpenAIChatBot/
├── chatbot.py         # Main chatbot script
├── requirements.txt   # Python dependencies
├── output.png         # Screenshot of the chatbot in action
├── .env               # Environment variables (not committed)
└── .gitignore
```

## Dependencies

- [openai](https://pypi.org/project/openai/) — OpenAI Python SDK
- [python-dotenv](https://pypi.org/project/python-dotenv/) — Loads environment variables from `.env`
