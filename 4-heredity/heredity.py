"""Bayesian inference for a simple genetic inheritance model."""
import csv
import itertools
import json
import sys

PROBS = {
    "gene": {2: 0.01, 1: 0.03, 0: 0.96},
    "trait": {
        2: {True: 0.65, False: 0.35},
        1: {True: 0.56, False: 0.44},
        0: {True: 0.01, False: 0.99},
    },
    "mutation": 0.01,
}


def load_data(filename):
    """Load a family CSV into a dictionary keyed by person name."""
    people = {}
    with open(filename, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            name = row["name"].strip()
            if not name:
                raise ValueError("Every person must have a name.")
            if name in people:
                raise ValueError(f"Duplicate person name: {name}")

            trait_value = row["trait"].strip()
            if trait_value not in {"", "0", "1"}:
                raise ValueError(f"Invalid trait value for {name}: {trait_value}")

            people[name] = {
                "mother": row["mother"].strip() or None,
                "father": row["father"].strip() or None,
                "trait": None if trait_value == "" else trait_value == "1",
            }

    for name, info in people.items():
        for parent_key in ("mother", "father"):
            parent = info[parent_key]
            if parent is not None and parent not in people:
                raise ValueError(f"{name} references unknown {parent_key}: {parent}")
            if parent == name:
                raise ValueError(f"{name} cannot be their own parent.")

    return people


def powerset(values):
    """Return every subset of values."""
    values = list(values)
    return [
        set(combination)
        for size in range(len(values) + 1)
        for combination in itertools.combinations(values, size)
    ]


def _gene_count(person, one_gene, two_genes):
    if person in two_genes:
        return 2
    if person in one_gene:
        return 1
    return 0


def _probability_of_passing_gene(parent, one_gene, two_genes):
    """Probability that a parent passes the gene, including mutation.

    A missing parent is treated as an unknown person drawn from the
    population's prior gene distribution.
    """
    mutation = PROBS["mutation"]

    if parent is None:
        return (
            PROBS["gene"][2] * (1 - mutation)
            + PROBS["gene"][1] * 0.5
            + PROBS["gene"][0] * mutation
        )

    genes = _gene_count(parent, one_gene, two_genes)
    if genes == 2:
        return 1 - mutation
    if genes == 1:
        return 0.5
    return mutation


def joint_probability(people, one_gene, two_genes, have_trait):
    """Calculate the joint probability of a complete gene/trait assignment."""
    probability = 1.0

    for person, info in people.items():
        genes = _gene_count(person, one_gene, two_genes)

        mother_pass = _probability_of_passing_gene(
            info["mother"], one_gene, two_genes
        )
        father_pass = _probability_of_passing_gene(
            info["father"], one_gene, two_genes
        )

        if info["mother"] is None and info["father"] is None:
            # Founders use the population prior directly.
            gene_probability = PROBS["gene"][genes]
        elif genes == 2:
            gene_probability = mother_pass * father_pass
        elif genes == 1:
            gene_probability = (
                mother_pass * (1 - father_pass)
                + (1 - mother_pass) * father_pass
            )
        else:
            gene_probability = (1 - mother_pass) * (1 - father_pass)

        has_trait = person in have_trait
        probability *= gene_probability * PROBS["trait"][genes][has_trait]

    return probability


def infer(people):
    """Return normalized gene-count and trait probabilities for each person."""
    if not people:
        raise ValueError("The family dataset is empty.")

    names = set(people)
    probabilities = {
        name: {
            "gene": {0: 0.0, 1: 0.0, 2: 0.0},
            "trait": {True: 0.0, False: 0.0},
        }
        for name in names
    }

    for have_trait in powerset(names):
        if any(
            people[name]["trait"] is not None
            and people[name]["trait"] != (name in have_trait)
            for name in names
        ):
            continue

        for one_gene in powerset(names - have_trait):
            for two_genes in powerset(names - have_trait - one_gene):
                joint = joint_probability(
                    people, one_gene, two_genes, have_trait
                )

                for name in names:
                    genes = _gene_count(name, one_gene, two_genes)
                    probabilities[name]["gene"][genes] += joint
                    probabilities[name]["trait"][name in have_trait] += joint

    for name, categories in probabilities.items():
        for values in categories.values():
            total = sum(values.values())
            if total == 0:
                raise ArithmeticError(
                    f"Could not normalize probabilities for {name}."
                )
            for value in values:
                values[value] /= total

    return probabilities


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python heredity.py data.csv")

    try:
        people = load_data(sys.argv[1])
        results = infer(people)
    except (OSError, ValueError, KeyError) as error:
        sys.exit(str(error))

    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
