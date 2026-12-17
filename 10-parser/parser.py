"""Parse English sentences with a context-free grammar and NLTK."""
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
    """Convert text to lowercase alphabetic tokens without downloading data."""
    tokenizer = nltk.tokenize.TreebankWordTokenizer()
    return [
        word.lower()
        for word in tokenizer.tokenize(sentence)
        if any(character.isalpha() for character in word)
    ]


def parse(sentence):
    """Return all parse trees for a sentence."""
    return list(ChartParser(GRAMMAR).parse(preprocess(sentence)))


def np_chunk(tree):
    """Return noun-phrase subtrees that contain no other noun phrase."""
    return [
        subtree
        for subtree in tree.subtrees(lambda node: node.label() == "NP")
        if not any(
            child is not subtree and child.label() == "NP"
            for child in subtree.subtrees()
        )
    ]


def main():
    sentence = input("Sentence: ")
    trees = parse(sentence)
    if not trees:
        print("Could not parse sentence.")
        return

    for tree in trees:
        tree.pretty_print()
        print("Noun Phrase Chunks:")
        for chunk in np_chunk(tree):
            print(" ".join(chunk.flatten()))


if __name__ == "__main__":
    main()
