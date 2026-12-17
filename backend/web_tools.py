
import os
from pathlib import Path

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


if not GEMINI_API_KEY:
    raise ValueError("Gemini API key not found")

if not TAVILY_API_KEY:
    raise ValueError("Tavily API key not found")


# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GEMINI_API_KEY
)


# Initialize web search tool
web_search_tool = TavilySearch(
    max_results=5,
    topic="general",
    search_depth="basic",
    include_answer=True
)


# Search the internet and generate an answer
def search_web(question):

    # Step 1: Search the internet
    search_results = web_search_tool.invoke({
        "query": question
    })

    # Step 2: Extract search results
    results = search_results.get("results", [])

    if not results:
        return {
            "answer": "No relevant information was found on the internet.",
            "sources": []
        }

    # Step 3: Prepare website information
    context = ""

    sources = []

    for item in results:

        title = item.get("title", "")
        content = item.get("content", "")
        url = item.get("url", "")

        context += f"""
        Title: {title}
        Information: {content}
        Website: {url}
        """

        sources.append({
            "title": title,
            "url": url
        })

    # Step 4: Ask Gemini to generate an answer
    prompt = f"""
    You are a helpful AI assistant.

    Answer the user's question using the
    following internet search results.

    User Question:
    {question}

    Internet Search Results:
    {context}

    Instructions:
    1. Give a clear and understandable answer.
    2. Use simple language.
    3. Organize the answer into paragraphs.
    4. Include important facts.
    5. Do not invent information.
    6. If the search results are insufficient,
       clearly mention that.
    7. Do not claim information is current
       unless supported by the search results.

    Answer:
    """

    response = llm.invoke(prompt)

    # Step 5: Return answer and sources
    return {
        "answer": response.content,
        "sources": sources
    }
