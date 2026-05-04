import webbrowser

def search_google(query):
    url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    webbrowser.open(url)
    return f"Searching Google for {query}."

def open_youtube():
    webbrowser.open("https://www.youtube.com")
    return "Opening YouTube."
