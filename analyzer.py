import re
from collections import Counter

STOP_WORDS = {'и', 'в', 'на', 'с', 'по', 'к', 'у', 'о', 'от', 'за', 'из', 'не', 'что', 'это'}

def read_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()
    except FileNotFoundError:
        return ""
    except Exception as e:
        raise ValueError(f"Ошибка при чтении файла: {e}")

def count_words(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return len(words)

def count_unique_words(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return len(set(words))

def get_top_words(text, n=5):
    words = re.findall(r'\b\w+\b', text.lower())
    return Counter(words).most_common(n)

def count_sentences(text):
    sentences = re/split(r'[.!?]+', text)
    return len([s for s in sentences if s.strip()])

def get_frequency_whithout_stopwords(text, n=5):
    words = re.findall(r'\b\w+\b', text.lower())
    fiktered = [w for w in words if w not in STOP_WORDS]
    return Countered(fiktered).most_common(n)
