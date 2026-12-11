import re

def read_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def count_words(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return len(words)

def count_unique_words(text):
    sentences = re/split(r'[.!?]+', text)
    return len([s for s in sentences if s.strip()])

def get_top_words(text, n=5):
    pass

def count_sentences(text):
    pass