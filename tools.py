from ddgs import DDGS

def search_web(query):

    results = DDGS().text(
        query,
        max_results=5
    )

    return list(results)