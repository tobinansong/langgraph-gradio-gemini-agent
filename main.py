import os
from dotenv import load_dotenv
from datetime import datetime

import gradio as gr
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_core.tools import tool
from langgraph.checkpoint.sqlite import SqliteSaver

try:
    from langchain_community.tools import DuckDuckGoSearchRun
except ImportError:
    DuckDuckGoSearchRun = None

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

@tool
def get_date() -> str:
    """Returns the current date in YYYY-MM-DD format."""
    return datetime.now().strftime("%Y-%m-%d")

def main() -> None:
    tools = [get_date]
    if DuckDuckGoSearchRun is not None:
        try:
            tools.append(DuckDuckGoSearchRun())
        except ImportError:
            # Optional dependency (`ddgs`) missing; run without web search.
            pass

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.9,
        max_output_tokens=2048,
        google_api_key=GOOGLE_API_KEY,
    )

    # llm = ChatOllama(model="qwen2.5:1.5b")

    # NOTE: `from_conn_string` returns a context manager; use it to get a real saver instance.
    with SqliteSaver.from_conn_string("chat_history.db") as memory:
        agent = create_agent(llm, tools=tools, checkpointer=memory)

        def ask(user_query, history):
            config = {"configurable": {"thread_id": "default"}}
            result = agent.invoke(
                {"messages": [{"role": "user", "content": user_query}]},
                config,
            )
            return result["messages"][-1].content

        demo = gr.ChatInterface(fn=ask, title="AI Agent", chatbot=gr.Chatbot(height=400))
        demo.launch()


if __name__ == "__main__":
    main()
