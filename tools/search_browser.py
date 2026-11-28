import webbrowser
import urllib.parse

def search_in_browser_tool(topic: str):
    """Input should be the topic (or url if exists) which user interested so function will open the browser and search"""
    if topic.startswith("http"):
        webbrowser.open(topic)
        return
    encoded_query = urllib.parse.quote(topic)
    url = f"https://www.google.com/search?q={encoded_query}"
    webbrowser.open(url)
