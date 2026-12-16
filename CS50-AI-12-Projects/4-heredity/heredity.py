"""Bayesian inference for a simple genetic inheritance model."""
import csv, itertools, json, sys

PROBS = {
    "gene": {2: 0.01, 1: 0.03, 0: 0.96},
    "trait": {2: {True: 0.65, False: 0.35}, 1: {True: 0.56, False: 0.44}, 0: {True: 0.01, False: 0.99}},
    "mutation": 0.01
}
def load_data(filename):
    people = {}
    with open(filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            people[row["name"]] = {"mother": row["mother"] or None, "father": row["father"] or None,
                                   "trait": None if row["trait"] == "" else row["trait"] == "1"}
    return people
def powerset(s):
    return [set(c) for r in range(len(s)+1) for c in itertools.combinations(s, r)]
def joint_probability(people, one_gene, two_genes, have_trait):
    p = 1.0
    for person, info in people.items():
        genes = 2 if person in two_genes else 1 if person in one_gene else 0
        if info["mother"] is None:
            gene_p = PROBS["gene"][genes]
        else:
            def pass_prob(parent):
                pg = 2 if parent in two_genes else 1 if parent in one_gene else 0
                return 1-PROBS["mutation"] if pg == 2 else PROBS["mutation"] if pg == 0 else 0.5
            mp, fp = pass_prob(info["mother"]), pass_prob(info["father"])
            gene_p = (mp*fp if genes == 2 else mp*(1-fp)+(1-mp)*fp if genes == 1 else (1-mp)*(1-fp))
        trait = person in have_trait
        p *= gene_p * PROBS["trait"][genes][trait]
    return p
def infer(people):
    names = set(people)
    probs = {n: {"gene": {0:0,1:0,2:0}, "trait": {True:0,False:0}} for n in names}
    for have_trait in powerset(names):
        if any(people[n]["trait"] is not None and people[n]["trait"] != (n in have_trait) for n in names): continue
        for one_gene in powerset(names-have_trait):
            for two_genes in powerset(names-have_trait-one_gene):
                p = joint_probability(people, one_gene, two_genes, have_trait)
                for n in names:
                    g = 2 if n in two_genes else 1 if n in one_gene else 0
                    probs[n]["gene"][g] += p
                    probs[n]["trait"][n in have_trait] += p
    for n in names:
        for category in probs[n]:
            total = sum(probs[n][category].values())
            for key in probs[n][category]: probs[n][category][key] /= total
    return probs
def main():
    if len(sys.argv) != 2: sys.exit("Usage: python heredity.py data.csv")
    print(json.dumps(infer(load_data(sys.argv[1])), indent=2))
if __name__ == "__main__": main()
