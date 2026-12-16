"""CFG-based sentence parser using NLTK."""
import nltk
from nltk import CFG
from nltk.parse import ChartParser
TERMINALS = r"""
Adj -> "country" | "dreadful" | "enigmatical" | "little" | "moist" | "red"
Adv -> "down" | "here" | "never"
Conj -> "and" | "until"
Det -> "a" | "an" | "his" | "my" | "the"
N -> "armchair" | "companion" | "day" | "door" | "hand" | "he" | "himself" | "holmes" | "home" | "i" | "mess" | "paint" | "palm" | "pipe" | "she" | "smile" | "thursday" | "walk" | "we"
P -> "at" | "before" | "in" | "of" | "on" | "to"
V -> "arrived" | "came" | "chuckled" | "had" | "lit" | "said" | "sat" | "smiled" | "tell" | "were"
"""
GRAMMAR = CFG.fromstring(r"""
S -> NP VP | S Conj S
NP -> N | Det N | Adj N | Det Adj N | NP PP
VP -> V | V NP | V PP | Adv VP | VP Adv | VP PP
PP -> P NP
""" + TERMINALS)
def preprocess(sentence):
    return [word.lower() for word in nltk.word_tokenize(sentence) if any(c.isalpha() for c in word)]
def parse(sentence):
    parser=ChartParser(GRAMMAR)
    return list(parser.parse(preprocess(sentence)))
def main():
    sentence=input("Sentence: ")
    trees=parse(sentence)
    if not trees: print("Could not parse sentence.")
    else:
        for tree in trees:
            tree.pretty_print()
            print("Noun Phrase Chunks:")
            for subtree in tree.subtrees(lambda t:t.label()=="NP"):
                if not any(child.label()=="NP" for child in subtree.subtrees(lambda t:t is not subtree)):
                    print(" ".join(subtree.leaves()))
if __name__=="__main__": main()
