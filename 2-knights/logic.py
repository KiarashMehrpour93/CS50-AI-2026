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

    def evaluate(self, model):
        if self.name not in model:
            raise KeyError(f"Symbol {self.name} is not in the model.")
        return bool(model[self.name])

    def formula(self):
        return self.name

    def symbols(self):
        return {self.name}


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
        if not self.conjuncts:
            return "True"
        return " ∧ ".join(item.formula() for item in self.conjuncts)

    def symbols(self):
        return set().union(*(item.symbols() for item in self.conjuncts))


class Or(Sentence):
    def __init__(self, *disjuncts):
        self.disjuncts = disjuncts

    def evaluate(self, model):
        return any(item.evaluate(model) for item in self.disjuncts)

    def formula(self):
        if not self.disjuncts:
            return "False"
        return " ∨ ".join(item.formula() for item in self.disjuncts)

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
    names = sorted(knowledge.symbols() | query.symbols())
    for mask in range(1 << len(names)):
        model = {
            name: bool(mask & (1 << index))
            for index, name in enumerate(names)
        }
        if knowledge.evaluate(model) and not query.evaluate(model):
            return False
    return True
