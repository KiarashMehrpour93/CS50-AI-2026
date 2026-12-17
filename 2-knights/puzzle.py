"""Knowledge bases for the four CS50 AI Knights and Knaves puzzles."""

from logic import And, Biconditional, Not, Or, Symbol, model_check


# Each symbol represents whether a character is a knight or a knave.
AKnight = Symbol("A is a Knight")
AKnave = Symbol("A is a Knave")
BKnight = Symbol("B is a Knight")
BKnave = Symbol("B is a Knave")
CKnight = Symbol("C is a Knight")
CKnave = Symbol("C is a Knave")


def exactly_one(first, second):
    """A person is one kind, but cannot be both kinds."""
    return And(
        Or(first, second),
        Not(And(first, second))
    )


# Puzzle 0:
# A says, "I am both a knight and a knave."
knowledge0 = And(
    exactly_one(AKnight, AKnave),
    Biconditional(AKnight, And(AKnight, AKnave))
)


# Puzzle 1:
# A says, "We are both knaves." B says nothing.
knowledge1 = And(
    exactly_one(AKnight, AKnave),
    exactly_one(BKnight, BKnave),
    Biconditional(AKnight, And(AKnave, BKnave))
)


# Puzzle 2:
# A says they are the same kind.
# B says they are different kinds.
same_kind = Or(
    And(AKnight, BKnight),
    And(AKnave, BKnave)
)
different_kinds = Or(
    And(AKnight, BKnave),
    And(AKnave, BKnight)
)
knowledge2 = And(
    exactly_one(AKnight, AKnave),
    exactly_one(BKnight, BKnave),
    Biconditional(AKnight, same_kind),
    Biconditional(BKnight, different_kinds)
)


# Puzzle 3:
# A says either "I am a knight" or "I am a knave", but the exact
# statement is unknown. Auxiliary symbols represent which statement
# A chose to say.
ASaidKnight = Symbol("A said I am a Knight")
ASaidKnave = Symbol("A said I am a Knave")

a_statement = Or(
    And(ASaidKnight, AKnight),
    And(ASaidKnave, AKnave)
)

knowledge3 = And(
    exactly_one(AKnight, AKnave),
    exactly_one(BKnight, BKnave),
    exactly_one(CKnight, CKnave),
    exactly_one(ASaidKnight, ASaidKnave),
    Biconditional(AKnight, a_statement),
    # B says both that A said "I am a knave" and that C is a knave.
    Biconditional(BKnight, ASaidKnave),
    Biconditional(BKnight, CKnave),
    # C says that A is a knight.
    Biconditional(CKnight, AKnight)
)


def main():
    """Print every character identity entailed by each knowledge base."""
    knowledge_bases = [
        knowledge0,
        knowledge1,
        knowledge2,
        knowledge3
    ]

    character_symbols = [
        AKnight,
        AKnave,
        BKnight,
        BKnave,
        CKnight,
        CKnave
    ]

    for index, knowledge in enumerate(knowledge_bases):
        print(f"Puzzle {index}")
        for symbol in character_symbols:
            if model_check(knowledge, symbol):
                print(f"    {symbol}")


if __name__ == "__main__":
    main()
