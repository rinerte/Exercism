import re

def count_words(sentence):
    mapping = {}
    for word in re.findall(r"[a-z0-9]+(?:'[a-z0-9]+)?", sentence.lower()):
        mapping[word] = mapping.get(word, 0) + 1

    return mapping