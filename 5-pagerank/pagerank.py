"""Estimate PageRank with random sampling and iterative convergence.

Implements the public CS50 AI PageRank function interfaces:
crawl, transition_model, sample_pagerank, and iterate_pagerank.
"""
import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def crawl(directory):
    """Return a corpus mapping each HTML page to its linked pages."""
    corpus = {}

    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue

        path = os.path.join(directory, filename)
        with open(path, encoding="utf-8") as file:
            contents = file.read()

        links = set(re.findall(r'<a\s+(?:[^>]*?)href="([^"]*)"', contents))
        corpus[filename] = links

    # Keep links to pages in this corpus. Self-links are valid links and
    # must not be discarded.
    for page in corpus:
        corpus[page] = {link for link in corpus[page] if link in corpus}

    return corpus


def transition_model(corpus, page, damping_factor):
    """Return the probability distribution for the next page."""
    if not corpus:
        raise ValueError("Corpus must contain at least one page.")
    if page not in corpus:
        raise ValueError(f"Unknown page: {page}")
    if not 0 <= damping_factor <= 1:
        raise ValueError("Damping factor must be between 0 and 1.")

    page_count = len(corpus)
    links = corpus[page]

    if not links:
        return {candidate: 1 / page_count for candidate in corpus}

    random_jump = (1 - damping_factor) / page_count
    followed_link = damping_factor / len(links)

    return {
        candidate: random_jump + (followed_link if candidate in links else 0)
        for candidate in corpus
    }


def sample_pagerank(corpus, damping_factor, n):
    """Estimate PageRank by sampling n pages from the random-surfer model."""
    if not corpus:
        raise ValueError("Corpus must contain at least one page.")
    if n <= 0:
        raise ValueError("Number of samples must be positive.")

    page = random.choice(list(corpus))
    counts = {candidate: 0 for candidate in corpus}

    for sample_index in range(n):
        counts[page] += 1
        if sample_index < n - 1:
            model = transition_model(corpus, page, damping_factor)
            pages = list(model)
            page = random.choices(pages, weights=[model[p] for p in pages], k=1)[0]

    return {candidate: counts[candidate] / n for candidate in corpus}


def iterate_pagerank(corpus, damping_factor):
    """Calculate PageRank until every page changes by less than 0.001."""
    if not corpus:
        raise ValueError("Corpus must contain at least one page.")
    if not 0 <= damping_factor <= 1:
        raise ValueError("Damping factor must be between 0 and 1.")

    page_count = len(corpus)
    ranks = {page: 1 / page_count for page in corpus}

    while True:
        updated = {}

        for page in corpus:
            incoming_rank = 0.0

            for source, links in corpus.items():
                if links:
                    if page in links:
                        incoming_rank += ranks[source] / len(links)
                else:
                    # A page with no outgoing links links to every page.
                    incoming_rank += ranks[source] / page_count

            updated[page] = (
                (1 - damping_factor) / page_count
                + damping_factor * incoming_rank
            )

        if all(abs(updated[page] - ranks[page]) < 0.001 for page in corpus):
            return updated

        ranks = updated


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")

    corpus = crawl(sys.argv[1])
    if not corpus:
        sys.exit("The corpus directory contains no HTML pages.")

    print("PageRank Results from Sampling")
    for page, rank in sample_pagerank(corpus, DAMPING, SAMPLES).items():
        print(f"  {page}: {rank:.4f}")

    print("PageRank Results from Iteration")
    for page, rank in iterate_pagerank(corpus, DAMPING).items():
        print(f"  {page}: {rank:.4f}")


if __name__ == "__main__":
    main()
