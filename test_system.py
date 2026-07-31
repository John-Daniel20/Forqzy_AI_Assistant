from modules.system import open_app

while True:
    app = input("Open: ")

    if app == "exit":
        break

    print(open_app(app))