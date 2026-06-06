from tools import search_web
from llm import ask_llm
from memory import save_chat, get_history
from logger import logger


def run_agent(query):

    logger.info("Saving memory")

    # Save user query
    save_chat(query)

    logger.info("Fetching conversation history")

    # Get previous conversation
    history = get_history()

    logger.info("Searching web")

    # Search internet
    search_results = search_web(query)

    logger.info(f"Found {len(search_results)} search results")

    # Create prompt
    prompt = f"""
You are a helpful AI Research Agent.

Conversation History:
{history}

User Question:
{query}

Web Search Results:
{search_results}

Instructions:
1. Read the user's question carefully.
2. Analyze the web search results.
3. Use conversation history if relevant.
4. Provide a clear and detailed answer.
5. Use simple beginner-friendly language.
"""

    logger.info("Calling Gemini")

    # Get answer from Gemini
    answer = ask_llm(prompt)

    logger.info("Response generated successfully")

    return answer