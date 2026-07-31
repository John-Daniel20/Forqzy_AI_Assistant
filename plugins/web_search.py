from modules.search import search_web
from modules.ai import ask_ai

NAME = "Web Search"

DESCRIPTION = "Searches the internet and summarizes the results."

COMMANDS = [
    "search"
]


def run(user):

    user = user.lower().strip()

    if not user.startswith("search"):
        return None

    query = user.replace("search", "").strip()

    if not query:
        return "What would you like me to search for?"

    results = search_web(query)

    return ask_ai(
        f"""
        Summarize these search results in a friendly way.

        {results}
        """
    )