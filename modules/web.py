import webbrowser

websites = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "github": "https://github.com",
    "chatgpt": "https://chat.openai.com",
    "gmail": "https://mail.google.com"
}

def open_website(site_name):
    site_name = site_name.lower()

    if site_name in websites:
        webbrowser.open(websites[site_name])
        return f"Opening {site_name}."

    return "I don't know that website yet."