"""Estimate PageRank using random sampling and iterative convergence."""
import os, random, re, sys
DAMPING = 0.85
SAMPLES = 10000
def crawl(directory):
    pages = {}
    for filename in os.listdir(directory):
        if filename.endswith(".html"):
            with open(os.path.join(directory, filename), encoding="utf-8") as f:
                pages[filename] = set(re.findall(r'<a\s+(?:[^>]*?)href="([^"]*)"', f.read()))
    for page in pages:
        pages[page] = {link for link in pages[page] if link in pages and link != page}
    return pages
def transition_model(corpus, page, damping_factor):
    n = len(corpus)
    links = corpus[page]
    if not links: return {p: 1/n for p in corpus}
    return {p: (damping_factor/len(links) if p in links else 0) + (1-damping_factor)/n for p in corpus}
def sample_pagerank(corpus, damping_factor, n):
    page = random.choice(list(corpus)); counts = {p:0 for p in corpus}
    for _ in range(n):
        counts[page] += 1
        model = transition_model(corpus, page, damping_factor)
        page = random.choices(list(model), weights=list(model.values()))[0]
    return {p: counts[p]/n for p in corpus}
def iterate_pagerank(corpus, damping_factor):
    n = len(corpus); ranks = {p:1/n for p in corpus}
    while True:
        new = {}
        for page in corpus:
            new[page] = (1-damping_factor)/n + damping_factor * sum(
                ranks[src] / (len(corpus[src]) if corpus[src] else n)
                for src in corpus if page in corpus[src] or not corpus[src])
        diff = max(abs(new[p]-ranks[p]) for p in corpus)
        ranks = new
        if diff < 0.001: return ranks
def main():
    if len(sys.argv) != 2: sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    print("Sampling:", sample_pagerank(corpus, DAMPING, SAMPLES))
    print("Iterative:", iterate_pagerank(corpus, DAMPING))
if __name__ == "__main__": main()
