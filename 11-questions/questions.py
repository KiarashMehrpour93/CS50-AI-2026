"""Rank text files and sentences for a query using TF-IDF and IDF."""
import math
import os
import re
import sys
from collections import Counter

FILE_MATCHES = 1
SENTENCE_MATCHES = 1
STOPWORDS = set("""
a an the and or but if while with to of in on for from by is are was were
be been being it this that these those i you he she we they me him her us
them my your his its our their am as at do does did have has had can could
will would should not no so than then there here what when where who whom
which why how about into over under after before again also very more most
""".split())


def tokenize(document):
    """Return lowercase alphabetic words with common stopwords removed."""
    words = re.findall(r"[a-z]+", document.lower())
    return [word for word in words if word not in STOPWORDS]


def compute_idfs(documents):
    """Compute inverse document frequency for every word in the corpus."""
    if not documents:
        return {}
    tokenized = {name: set(tokenize(text)) for name, text in documents.items()}
    vocabulary = set().union(*tokenized.values())
    total_documents = len(documents)
    return {
        word: math.log(total_documents / sum(word in words for words in tokenized.values()))
        for word in vocabulary
    }


def top_files(query, files, idfs, n):
    """Return the n files with the highest query TF-IDF score."""
    if n <= 0:
        return []
    scores = {}
    for filename, document in files.items():
        frequencies = Counter(tokenize(document))
        scores[filename] = sum(
            frequencies[word] * idfs.get(word, 0) for word in query
        )
    return sorted(files, key=lambda filename: (-scores[filename], filename))[:n]


def top_sentences(query, sentences, idfs, n):
    """Return the n best sentences by matching-word measure and density."""
    if n <= 0:
        return []

    def sentence_score(sentence):
        words = tokenize(sentence)
        word_set = set(words)
        matching_measure = sum(idfs.get(word, 0) for word in query if word in word_set)
        density = sum(words.count(word) for word in query) / len(words) if words else 0
        return matching_measure, density

    return sorted(
        sentences,
        key=lambda sentence: (
            -sentence_score(sentence)[0],
            -sentence_score(sentence)[1],
            sentence
        )
    )[:n]


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python questions.py corpus_directory")

    directory = sys.argv[1]
    if not os.path.isdir(directory):
        sys.exit(f"Corpus directory not found: {directory}")

    files = {}
    for filename in sorted(os.listdir(directory)):
        path = os.path.join(directory, filename)
        if filename.endswith(".txt") and os.path.isfile(path):
            with open(path, encoding="utf-8") as file:
                files[filename] = file.read()

    if not files:
        sys.exit("No .txt documents found in the corpus.")

    file_idfs = compute_idfs(files)
    query = set(tokenize(input("Query: ")))
    if not query:
        sys.exit("Please enter a query containing at least one searchable word.")

    filenames = top_files(query, files, file_idfs, FILE_MATCHES)
    sentences = []
    for filename in filenames:
        sentences.extend(
            sentence.strip()
            for sentence in re.split(r"(?<=[.!?])\s+", files[filename])
            if sentence.strip()
        )

    if not sentences:
        print("No sentences found.")
        return

    sentence_idfs = compute_idfs({str(i): sentence for i, sentence in enumerate(sentences)})
    for sentence in top_sentences(query, sentences, sentence_idfs, SENTENCE_MATCHES):
        print(sentence)


if __name__ == "__main__":
    main()
