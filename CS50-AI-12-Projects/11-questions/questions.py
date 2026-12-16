"""Rank passages and sentences for a query using TF-IDF and IDF."""
import math, os, re, string, sys
from collections import Counter
FILE_MATCHES = 1
SENTENCE_MATCHES = 1
def tokenize(document):
    words=re.findall(r"[a-zA-Z]+",document.lower())
    stop=set("""a an the and or but if while with to of in on for from by is are was were be been being it this that these those i you he she we they me him her us them my your his its our their""".split())
    return [w for w in words if w not in stop]
def compute_idfs(documents):
    idfs={}
    n=len(documents)
    vocabulary=set().union(*(set(tokenize(d)) for d in documents.values()))
    for word in vocabulary:
        idfs[word]=math.log(n/sum(word in set(tokenize(doc)) for doc in documents.values()))
    return idfs
def top_files(query,files,idfs,n):
    scores={}
    for name,doc in files.items():
        words=tokenize(doc); counts=Counter(words)
        scores[name]=sum(counts[w]*idfs.get(w,0) for w in query)
    return sorted(files,key=lambda f:(-scores[f],f))[:n]
def top_sentences(query,sentences,idfs,n):
    def score(sentence):
        words=tokenize(sentence); counts=Counter(words)
        mw=sum(idfs.get(w,0) for w in query if w in words)
        density=sum(counts[w] for w in query)/len(words) if words else 0
        return mw,density
    return sorted(sentences,key=lambda s:(-score(s)[0],-score(s)[1],s))[:n]
def main():
    if len(sys.argv)!=2: sys.exit("Usage: python questions.py corpus_directory")
    files={}
    for name in os.listdir(sys.argv[1]):
        if name.endswith(".txt"):
            with open(os.path.join(sys.argv[1],name),encoding="utf-8") as f: files[name]=f.read()
    idfs=compute_idfs(files)
    query=set(tokenize(input("Query: ")))
    filenames=top_files(query,files,idfs,FILE_MATCHES)
    sentences=[]
    for name in filenames:
        sentences += [s.strip() for s in re.split(r"(?<=[.!?])\s+",files[name]) if s.strip()]
    print("\n".join(top_sentences(query,sentences,idfs,SENTENCE_MATCHES)))
if __name__=="__main__": main()
