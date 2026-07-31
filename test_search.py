from modules.search import search_web

while True:
    query = input("Search: ")

    if query.lower() == "exit":
        break

    print(search_web(query))