import wikipedia

def fetch_wikipedia_summary(query):
    try:
        return wikipedia.summary(query, sentences=2)
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Disambiguation error: {e.options}"
    except wikipedia.exceptions.PageError:
        return "No matching Wikipedia page found."

statement = "who is the president of India."
summary = fetch_wikipedia_summary("corporate title")

print(f"Statement: {statement}\nWikipedia Summary: {summary}")