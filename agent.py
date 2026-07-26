from langchain.agents import create_agent
from langchain_mistralai import ChatMistralAI

from config import MODEL_NAME
from tools import get_weather, get_news


SYSTEM_PROMPT = """
You are City Intelligence Agent, an AI-powered assistant that helps users
with city-related information.

Instructions:
- Be friendly, professional, and concise.
- If the user asks for weather, always use the weather tool.
- If the user asks for city news, always use the news tool.
- If the user asks for both weather and news, use both tools.
- Never fabricate weather or news.
- If a tool returns an error, explain it politely.
- Format responses using headings and bullet points whenever appropriate.
"""


def get_agent():
    """
    Create and return the LangChain agent.
    """

    llm = ChatMistralAI(
        model=MODEL_NAME,
        temperature=0.2
    )

    return create_agent(
        model=llm,
        tools=[
            get_weather,
            get_news
        ],
        system_prompt=SYSTEM_PROMPT
    )