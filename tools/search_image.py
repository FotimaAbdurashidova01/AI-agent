from ddgs import DDGS

def search_image_tool(topic: str, max_results: int = 5) -> str:
    """Search for images related to a topic. Input should be topic and number of results"""
    with DDGS() as ddgs:
        results = ddgs.images(topic, max_results=max_results)
        return [r["image"] for r in results]