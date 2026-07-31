from modules.web import open_website

while True:
    site = input("Open website: ")

    if site.lower() == "exit":
        break

    print(open_website(site))