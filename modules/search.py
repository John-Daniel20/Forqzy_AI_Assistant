from ddgs import DDGS

def search_web(query):
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=5))

    if not results:
        return "I couldn't find anything."

    answer = ""

    for i, result in enumerate(results, 1):
        answer += f"{i}. {result['title']}\n"
        answer += f"{result['href']}\n\n"

    return answer