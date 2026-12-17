"""Knowledge bases for the classic Knights and Knaves puzzles."""
from logic import And, Biconditional, Not, Or, Symbol

A = Symbol("A")
B = Symbol("B")
C = Symbol("C")

# Puzzle 0: A says "I am both a knight and a knave."
knowledge0 = And(Biconditional(A, And(A, Not(A))))

# Puzzle 1: A says "We are both knaves."
knowledge1 = And(Biconditional(A, And(Not(A), Not(B))))

# Puzzle 2: A says "We are the same kind."
knowledge2 = And(Biconditional(A, Biconditional(A, B)))

# Puzzle 3: A says "I am a knight or I am a knave."
# B says "A said that A is a knave."
knowledge3 = And(
    Biconditional(A, Or(A, Not(A))),
    Biconditional(B, Not(A))
)


if __name__ == "__main__":
    from logic import model_check
    for index, knowledge in enumerate((knowledge0, knowledge1, knowledge2, knowledge3)):
        print(f"Puzzle {index}:")
        for person in (A, B, C):
            if person in knowledge.symbols():
                print(f"  {person.name} is a Knight:", model_check(knowledge, person))
