"""Rank documents and sentences for a query using TF-IDF and IDF."""
import math
import os
import string
import sys

import nltk
from nltk.corpus import stopwords

FILE_MATCHES = 1
SENTENCE_MATCHES = 1


def load_files(directory):
    """Return a mapping from each .txt filename to its contents."""
    files = {}
    for filename in sorted(os.listdir(directory)):
        path = os.path.join(directory, filename)
        if filename.endswith(".txt") and os.path.isfile(path):
            with open(path, encoding="utf-8") as file:
                files[filename] = file.read()
    return files


def tokenize(document):
    """Tokenize text, lowercase words, and remove punctuation and stopwords."""
    stop_words = set(stopwords.words("english"))
    return [
        word.lower()
        for word in nltk.word_tokenize(document)
        if word not in string.punctuation and word.lower() not in stop_words
    ]


def compute_idfs(documents):
    """Compute inverse document frequency for every word in tokenized documents."""
    if not documents:
        return {}
    vocabulary = set().union(*(set(words) for words in documents.values()))
    total_documents = len(documents)
    return {
        word: math.log(
            total_documents
            / sum(word in words for words in documents.values())
        )
        for word in vocabulary
    }


def top_files(query, files, idfs, n):
    """Return the n filenames with the highest query TF-IDF score."""
    if n <= 0:
        return []
    scores = {}
    for filename, words in files.items():
        scores[filename] = sum(
            words.count(word) * idfs.get(word, 0)
            for word in query
        )
    return sorted(files, key=lambda filename: -scores[filename])[:n]


def top_sentences(query, sentences, idfs, n):
    """Rank sentences by matching-word IDF measure, then query term density."""
    if n <= 0:
        return []

    def score(sentence, words):
        word_set = set(words)
        matching_measure = sum(
            idfs.get(word, 0) for word in query if word in word_set
        )
        density = (
            sum(word in query for word in words) / len(words)
            if words else 0
        )
        return matching_measure, density

    ranked = sorted(
        sentences,
        key=lambda sentence: (
            -score(sentence, sentences[sentence])[0],
            -score(sentence, sentences[sentence])[1],
        ),
    )
    return ranked[:n]


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python questions.py corpus_directory")

    try:
        files = load_files(sys.argv[1])
    except OSError as error:
        sys.exit(f"Could not load corpus: {error}")
    if not files:
        sys.exit("No .txt files found in the corpus directory.")

    file_words = {filename: tokenize(text) for filename, text in files.items()}
    file_idfs = compute_idfs(file_words)
    query = set(tokenize(input("Query: ")))
    if not query:
        sys.exit("Please enter a query containing searchable words.")

    filenames = top_files(query, file_words, file_idfs, FILE_MATCHES)
    sentences = {}
    for filename in filenames:
        for sentence in nltk.sent_tokenize(files[filename]):
            sentence = sentence.strip()
            if sentence:
                sentences[sentence] = tokenize(sentence)

    if not sentences:
        print("No sentences found.")
        return

    sentence_idfs = compute_idfs(sentences)
    matches = top_sentences(query, sentences, sentence_idfs, SENTENCE_MATCHES)
    for sentence in matches:
        print(sentence)


if __name__ == "__main__":
    main()
