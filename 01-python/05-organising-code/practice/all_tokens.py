from review_stats.text_tools import tokenise


def all_tokens(reviews):
    tokens = []
    for review in reviews:
        tokens += tokenise(review)
    return tokens


reviews = ["Great kettle!", None, "Too loud."]
print(all_tokens(reviews))
