#!/usr/bin/python3
from tools.websearch import search_web

if __name__ == "__main__":

    results = search_web(
        query="Python agent architecture",
        max_results=5,
        country="US",
        search_lang="en"
    )

    for result in results["results"]:
        print("\nTitle:", result["title"])
        print("URL:", result["url"])
        print("Description:", result["description"])
