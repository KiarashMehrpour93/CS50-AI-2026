"""Propositional logic and model checking for the Knights and Knaves puzzles."""

import itertools


class Sentence:
    """Base class for logical sentences."""

    def evaluate(self, model):
        raise NotImplementedError

    def symbols(self):
        raise NotImplementedError


class Symbol(Sentence):
    """A propositional symbol."""

    def __init__(self, name):
        self.name = name

    def __hash__(self):
        return hash(self.name)

    def __eq__(self, other):
        return isinstance(other, Symbol) and self.name == other.name

    def __repr__(self):
        return self.name

    def evaluate(self, model):
        return bool(model.get(self, False))

    def symbols(self):
        return {self}


class Not(Sentence):
    """Logical negation."""

    def __init__(self, operand):
        self.operand = operand

    def evaluate(self, model):
        return not self.operand.evaluate(model)

    def symbols(self):
        return self.operand.symbols()

    def __repr__(self):
        return f"Not({self.operand})"


class And(Sentence):
    """Logical conjunction."""

    def __init__(self, *conjuncts):
        self.conjuncts = conjuncts

    def evaluate(self, model):
        return all(sentence.evaluate(model) for sentence in self.conjuncts)

    def symbols(self):
        result = set()
        for sentence in self.conjuncts:
            result |= sentence.symbols()
        return result

    def __repr__(self):
        parts = ", ".join(map(str, self.conjuncts))
        return f"And({parts})"


class Or(Sentence):
    """Logical disjunction (inclusive OR)."""

    def __init__(self, *disjuncts):
        self.disjuncts = disjuncts

    def evaluate(self, model):
        return any(sentence.evaluate(model) for sentence in self.disjuncts)

    def symbols(self):
        result = set()
        for sentence in self.disjuncts:
            result |= sentence.symbols()
        return result

    def __repr__(self):
        parts = ", ".join(map(str, self.disjuncts))
        return f"Or({parts})"


class Implication(Sentence):
    """Logical implication."""

    def __init__(self, antecedent, consequent):
        self.antecedent = antecedent
        self.consequent = consequent

    def evaluate(self, model):
        return (
            not self.antecedent.evaluate(model)
            or self.consequent.evaluate(model)
        )

    def symbols(self):
        return self.antecedent.symbols() | self.consequent.symbols()

    def __repr__(self):
        return f"Implication({self.antecedent}, {self.consequent})"


class Biconditional(Sentence):
    """Logical equivalence."""

    def __init__(self, left, right):
        self.left = left
        self.right = right

    def evaluate(self, model):
        return self.left.evaluate(model) == self.right.evaluate(model)

    def symbols(self):
        return self.left.symbols() | self.right.symbols()

    def __repr__(self):
        return f"Biconditional({self.left}, {self.right})"


def model_check(knowledge, query):
    """Return True exactly when knowledge entails query."""
    all_symbols = knowledge.symbols() | query.symbols()

    for values in itertools.product([False, True], repeat=len(all_symbols)):
        model = dict(zip(all_symbols, values))
        if knowledge.evaluate(model) and not query.evaluate(model):
            return False

    return True
