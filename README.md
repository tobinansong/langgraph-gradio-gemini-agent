# AI Agent with Gradio Chat Interface

A conversational AI agent built with **LangChain**, **LangGraph**, and **Google Gemini**, featuring tool-calling capabilities, persistent conversation memory, web search, and a browser-based chat UI powered by **Gradio**.

---

## Features

- **Google Gemini Integration** — Powered by Gemini 2.5 Flash for fast, accurate responses with full tool-calling support.
- **Web Search** — Built-in DuckDuckGo search tool lets the agent look up real-time information from the web.
- **Date Tool** — A simple tool that returns today's date, demonstrating how to build custom agent tools.
- **Conversation Memory** — Chat history is persisted to a local SQLite database via LangGraph's `SqliteSaver`, so the agent remembers context across messages.
- **Gradio Web UI** — A clean, browser-based chat interface for interacting with the agent.
- **Ollama Support** — Optional local model support via Ollama (e.g., `qwen2.5:1.5b`) for offline/private use.

---

## Architecture

```
User  <-->  Gradio Chat UI  <-->  LangGraph Agent
                                      |
                          +-----------+-----------+
                          |           |           |
                      get_date   web_search   Gemini LLM
                                                  |
                                           SQLite Memory
                                         (chat_history.db)
```

The agent is built using LangGraph's `create_agent`, which creates a ReAct-style agent that can reason about which tools to call. Conversation state is checkpointed to SQLite so the agent maintains context across turns.

---

## Project Structure

```
langchain-gemini-agent/
├── main.py              # Application entry point (agent, tools, Gradio UI)
├── .env                 # Environment variables (API keys) — not committed
├── .gitignore           # Git ignore rules
├── requirements.txt     # Python dependencies
├── chat_history.db      # SQLite database for conversation memory (auto-created)
└── README.md            # This file
```

---

## Prerequisites

- **Python 3.10+**
- A [Google AI API key](https://aistudio.google.com/apikey) for Gemini
- (Optional) [Ollama](https://ollama.com/) for local model support

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/tobinansong/langchain-gemini-agent.git
cd langchain-gemini-agent
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your_google_api_key_here
```

### 5. Run the application

```bash
python main.py
```

Open the URL shown in the terminal (typically http://127.0.0.1:7860) in your browser.

---

## Example Questions

| Question | Tool Used |
|----------|-----------|
| "What is today's date?" | `get_date` |
| "Search for the latest AI news" | `duckduckgo_search` |
| "What did I just ask you?" | Memory (SQLite) |
| "Explain quantum computing" | LLM only |

---

## Available Tools

| Tool | Description |
|------|-------------|
| `get_date` | Returns the current date in YYYY-MM-DD format |
| `duckduckgo_search` | Searches the web using DuckDuckGo (no API key required) |

### Adding Custom Tools

Define a function with the `@tool` decorator and add it to the tools list:

```python
@tool
def get_weather(city: str) -> str:
    """Returns the current weather for a given city."""
    return f"The weather in {city} is sunny."
```

Then include it in `main()`:

```python
tools = [get_date, web_search, get_weather]
```

---

## Switching to a Local Model (Ollama)

To run the agent entirely offline using a local model:

1. Install and start [Ollama](https://ollama.com/)
2. Pull a model that supports tool calling:
   ```bash
   ollama pull qwen2.5:7b
   ```
3. In `main.py`, comment out the Gemini line and uncomment the Ollama line:
   ```python
   # llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", ...)
   llm = ChatOllama(model="qwen2.5:7b")
   ```

> **Note:** Small models (< 3B parameters) may not reliably support tool calling. Use 7B+ for best results.

---

## Dependencies

| Package | Purpose |
|---------|---------|
| `langchain` | Agent framework and orchestration |
| `langchain-google-genai` | Google Gemini LLM integration |
| `langchain-ollama` | Ollama local model integration |
| `langchain-community` | Community tools (DuckDuckGo search) |
| `langgraph` | Agent execution graph |
| `langgraph-checkpoint-sqlite` | SQLite-based conversation memory |
| `gradio` | Web-based chat UI |
| `python-dotenv` | Load environment variables from `.env` |
| `ddgs` | DuckDuckGo search backend |

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ImportError: ChatGoogleGenerativeAI` | `pip install langchain-google-genai` |
| `model does not support tools` | Use a larger model (Gemini or Ollama 7B+) |
| `404 NOT_FOUND` for a model | Model name may be outdated — check [Google AI docs](https://ai.google.dev/models) |
| Gradio UI not loading | Ensure port 7860 is free; check terminal for the correct URL |
| Web search not working | `pip install duckduckgo-search` — it's optional and the agent works without it |
