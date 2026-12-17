"""Propositional logic primitives and model checking for Knights puzzles."""


class Sentence:
    def evaluate(self, model):
        raise NotImplementedError

    def formula(self):
        raise NotImplementedError

    def symbols(self):
        raise NotImplementedError

    def __repr__(self):
        return self.formula()


class Symbol(Sentence):
    def __init__(self, name):
        if not isinstance(name, str) or not name:
            raise ValueError("Symbol name must be a non-empty string.")
        self.name = name

    def __hash__(self):
        return hash(self.name)

    def __eq__(self, other):
        return isinstance(other, Symbol) and self.name == other.name

    def evaluate(self, model):
        if self in model:
            return bool(model[self])
        if self.name in model:
            return bool(model[self.name])
        raise KeyError(f"Symbol {self.name} is not in the model.")

    def formula(self):
        return self.name

    def symbols(self):
        return {self}


class Not(Sentence):
    def __init__(self, operand):
        self.operand = operand

    def evaluate(self, model):
        return not self.operand.evaluate(model)

    def formula(self):
        return f"¬({self.operand.formula()})"

    def symbols(self):
        return self.operand.symbols()


class And(Sentence):
    def __init__(self, *conjuncts):
        self.conjuncts = conjuncts

    def evaluate(self, model):
        return all(item.evaluate(model) for item in self.conjuncts)

    def formula(self):
        return "True" if not self.conjuncts else " ∧ ".join(
            item.formula() for item in self.conjuncts
        )

    def symbols(self):
        return set().union(*(item.symbols() for item in self.conjuncts))


class Or(Sentence):
    def __init__(self, *disjuncts):
        self.disjuncts = disjuncts

    def evaluate(self, model):
        return any(item.evaluate(model) for item in self.disjuncts)

    def formula(self):
        return "False" if not self.disjuncts else " ∨ ".join(
            item.formula() for item in self.disjuncts
        )

    def symbols(self):
        return set().union(*(item.symbols() for item in self.disjuncts))


class Implication(Sentence):
    def __init__(self, antecedent, consequent):
        self.antecedent = antecedent
        self.consequent = consequent

    def evaluate(self, model):
        return not self.antecedent.evaluate(model) or self.consequent.evaluate(model)

    def formula(self):
        return f"({self.antecedent.formula()}) => ({self.consequent.formula()})"

    def symbols(self):
        return self.antecedent.symbols() | self.consequent.symbols()


class Biconditional(Sentence):
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def evaluate(self, model):
        return self.left.evaluate(model) == self.right.evaluate(model)

    def formula(self):
        return f"({self.left.formula()}) <=> ({self.right.formula()})"

    def symbols(self):
        return self.left.symbols() | self.right.symbols()


def model_check(knowledge, query):
    """Return True iff every model satisfying knowledge also satisfies query."""
    symbols = sorted(knowledge.symbols() | query.symbols(), key=lambda symbol: symbol.name)
    for mask in range(1 << len(symbols)):
        model = {
            symbol: bool(mask & (1 << index))
            for index, symbol in enumerate(symbols)
        }
        if knowledge.evaluate(model) and not query.evaluate(model):
            return False
    return True
