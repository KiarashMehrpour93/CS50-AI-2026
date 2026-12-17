"""Constraint-satisfaction solver for crossword puzzles."""
import sys
from crossword import Crossword


class CrosswordCreator:
    def __init__(self, crossword):
        self.crossword = crossword
        self.domains = {
            variable: set(crossword.words)
            for variable in crossword.variables
        }

    def letter_grid(self, assignment):
        grid = [
            [None for _ in range(self.crossword.width)]
            for _ in range(self.crossword.height)
        ]
        for variable, word in assignment.items():
            for index, (i, j) in enumerate(variable.cells):
                grid[i][j] = word[index]
        return grid

    def print(self, assignment):
        letters = self.letter_grid(assignment)
        for i in range(self.crossword.height):
            print("".join(
                letters[i][j] if self.crossword.structure[i][j] and letters[i][j]
                else "█" if not self.crossword.structure[i][j]
                else " "
                for j in range(self.crossword.width)
            ))

    def save(self, assignment, filename):
        from PIL import Image, ImageDraw, ImageFont
        cell_size = 100
        border = 2
        image = Image.new(
            "RGB",
            (self.crossword.width * cell_size, self.crossword.height * cell_size),
            "white"
        )
        draw = ImageDraw.Draw(image)
        letters = self.letter_grid(assignment)
        for i in range(self.crossword.height):
            for j in range(self.crossword.width):
                x, y = j * cell_size, i * cell_size
                if not self.crossword.structure[i][j]:
                    draw.rectangle((x, y, x + cell_size, y + cell_size), fill="black")
                else:
                    draw.rectangle(
                        (x, y, x + cell_size, y + cell_size),
                        outline="black", width=border
                    )
                    if letters[i][j]:
                        draw.text((x + 30, y + 25), letters[i][j], fill="black")
        image.save(filename)

    def enforce_node_consistency(self):
        for variable in self.domains:
            self.domains[variable] = {
                word for word in self.domains[variable]
                if len(word) == variable.length
            }

    def revise(self, x, y):
        overlap = self.crossword.overlaps[x, y]
        if overlap is None:
            return False
        i, j = overlap
        revised = {
            word for word in self.domains[x]
            if not any(word[i] == other[j] for other in self.domains[y])
        }
        if revised:
            self.domains[x] -= revised
            return True
        return False

    def ac3(self, arcs=None):
        queue = list(arcs) if arcs is not None else [
            (x, y) for x in self.crossword.variables
            for y in self.crossword.neighbors(x)
        ]
        while queue:
            x, y = queue.pop(0)
            if self.revise(x, y):
                if not self.domains[x]:
                    return False
                queue.extend(
                    (neighbor, x)
                    for neighbor in self.crossword.neighbors(x)
                    if neighbor != y
                )
        return True

    def assignment_complete(self, assignment):
        return set(assignment) == self.crossword.variables

    def consistent(self, assignment):
        if len(set(assignment.values())) != len(assignment):
            return False
        for variable, word in assignment.items():
            if word not in self.domains[variable] or len(word) != variable.length:
                return False
        for x in assignment:
            for y in self.crossword.neighbors(x):
                if y in assignment:
                    i, j = self.crossword.overlaps[x, y]
                    if assignment[x][i] != assignment[y][j]:
                        return False
        return True

    def order_domain_values(self, var, assignment):
        def elimination_count(word):
            count = 0
            for neighbor in self.crossword.neighbors(var):
                if neighbor in assignment:
                    continue
                i, j = self.crossword.overlaps[var, neighbor]
                count += sum(
                    word[i] != other[j] for other in self.domains[neighbor]
                )
            return count
        return sorted(self.domains[var], key=lambda word: (elimination_count(word), word))

    def select_unassigned_variable(self, assignment):
        unassigned = [
            variable for variable in self.crossword.variables
            if variable not in assignment
        ]
        return min(
            unassigned,
            key=lambda variable: (
                len(self.domains[variable]),
                -len(self.crossword.neighbors(variable)),
                variable.i, variable.j, variable.direction
            )
        )

    def backtrack(self, assignment):
        if self.assignment_complete(assignment):
            return assignment
        variable = self.select_unassigned_variable(assignment)
        for word in self.order_domain_values(variable, assignment):
            candidate = dict(assignment)
            candidate[variable] = word
            if not self.consistent(candidate):
                continue
            saved_domains = {
                key: set(values) for key, values in self.domains.items()
            }
            self.domains[variable] = {word}
            if self.ac3() and all(self.domains.values()):
                result = self.backtrack(candidate)
                if result is not None:
                    return result
            self.domains = saved_domains
        return None

    def solve(self):
        self.enforce_node_consistency()
        if not self.ac3():
            return None
        return self.backtrack({})


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit("Usage: python generate.py structure words [output.png]")
    crossword = Crossword(sys.argv[1], sys.argv[2])
    creator = CrosswordCreator(crossword)
    assignment = creator.solve()
    if assignment is None:
        print("No solution.")
        return
    creator.print(assignment)
    if len(sys.argv) == 4:
        creator.save(assignment, sys.argv[3])


if __name__ == "__main__":
    main()
