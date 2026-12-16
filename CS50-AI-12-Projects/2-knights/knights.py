"""Solve the Knights and Knaves puzzle using propositional model checking."""
import itertools

class Symbol:
    def __init__(self, name): self.name = name
    def __hash__(self): return hash(self.name)
    def __eq__(self, other): return isinstance(other, Symbol) and self.name == other.name
    def __repr__(self): return self.name

class Not:
    def __init__(self, op): self.op = op
class And:
    def __init__(self, *ops): self.ops = ops
class Or:
    def __init__(self, *ops): self.ops = ops
class Implication:
    def __init__(self, left, right): self.left, self.right = left, right
class Biconditional:
    def __init__(self, left, right): self.left, self.right = left, right

def symbols(sentence):
    if isinstance(sentence, Symbol): return {sentence}
    if isinstance(sentence, Not): return symbols(sentence.op)
    if isinstance(sentence, (And, Or)): return set().union(*(symbols(x) for x in sentence.ops))
    if isinstance(sentence, (Implication, Biconditional)): return symbols(sentence.left) | symbols(sentence.right)
    return set()

def evaluate(sentence, model):
    if isinstance(sentence, bool): return sentence
    if isinstance(sentence, Symbol): return model.get(sentence, False)
    if isinstance(sentence, Not): return not evaluate(sentence.op, model)
    if isinstance(sentence, And): return all(evaluate(x, model) for x in sentence.ops)
    if isinstance(sentence, Or): return any(evaluate(x, model) for x in sentence.ops)
    if isinstance(sentence, Implication): return (not evaluate(sentence.left, model)) or evaluate(sentence.right, model)
    if isinstance(sentence, Biconditional): return evaluate(sentence.left, model) == evaluate(sentence.right, model)
    raise TypeError("Unknown sentence")

def model_check(knowledge, query):
    syms = symbols(knowledge) | symbols(query)
    for values in itertools.product([False, True], repeat=len(syms)):
        model = dict(zip(syms, values))
        if evaluate(knowledge, model) and not evaluate(query, model): return False
    return True

# Symbols describe whether each person is a knight.
A, B, C = Symbol("A is a Knight"), Symbol("B is a Knight"), Symbol("C is a Knight")
knowledge0 = And(Biconditional(A, A))
knowledge1 = And(Biconditional(A, Not(A)))
knowledge2 = And(Biconditional(A, Or(A, B)))
knowledge3 = And(Biconditional(A, And(A, B)))
knowledge4 = And(Biconditional(A, Or(A, B)), Biconditional(B, Not(A)))
knowledge5 = And(Biconditional(A, And(A, B)), Biconditional(B, Or(A, B)))
knowledge6 = And(Biconditional(A, Or(B, C)), Biconditional(B, Not(A)), Biconditional(C, C))

if __name__ == "__main__":
    for i, k in enumerate([knowledge0, knowledge1, knowledge2, knowledge3, knowledge4, knowledge5, knowledge6]):
        print(f"Knowledge {i}:")
        for s in sorted(symbols(k), key=lambda x: x.name):
            print(" ", s, model_check(k, s))
