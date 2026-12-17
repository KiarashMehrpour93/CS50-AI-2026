"""Crossword puzzle representation and variable definitions."""
class Variable:
    ACROSS = "across"
    DOWN = "down"

    def __init__(self, i, j, direction, length):
        if direction not in (Variable.ACROSS, Variable.DOWN):
            raise ValueError("Direction must be across or down.")
        if length <= 0:
            raise ValueError("Variable length must be positive.")
        self.i, self.j = i, j
        self.direction, self.length = direction, length
        self.cells = set()
        for offset in range(length):
            row = i + (offset if direction == Variable.DOWN else 0)
            col = j + (offset if direction == Variable.ACROSS else 0)
            self.cells.add((row, col))

    def ordered_cells(self):
        return [
            (self.i + (k if self.direction == Variable.DOWN else 0),
             self.j + (k if self.direction == Variable.ACROSS else 0))
            for k in range(self.length)
        ]

    def __hash__(self):
        return hash((self.i, self.j, self.direction, self.length))

    def __eq__(self, other):
        return isinstance(other, Variable) and (
            self.i, self.j, self.direction, self.length
        ) == (other.i, other.j, other.direction, other.length)

    def __lt__(self, other):
        return (self.i, self.j, self.direction, self.length) < (
            other.i, other.j, other.direction, other.length
        )

    def __repr__(self):
        return f"Variable({self.i}, {self.j}, {self.direction}, {self.length})"


class Crossword:
    def __init__(self, structure_file, words_file):
        with open(structure_file, encoding="utf-8") as file:
            contents = [line.rstrip("\r\n") for line in file]
        if not contents or not any(contents):
            raise ValueError("Crossword structure is empty.")
        self.height = len(contents)
        self.width = max(len(line) for line in contents)
        self.structure = [
            [char != "#" for char in line.ljust(self.width, "#")]
            for line in contents
        ]

        with open(words_file, encoding="utf-8") as file:
            self.words = {
                line.strip().upper() for line in file if line.strip()
            }

        self.variables = set()
        for i in range(self.height):
            for j in range(self.width):
                if not self.structure[i][j]:
                    continue
                if j == 0 or not self.structure[i][j - 1]:
                    length = 0
                    while j + length < self.width and self.structure[i][j + length]:
                        length += 1
                    if length > 1:
                        self.variables.add(Variable(i, j, Variable.ACROSS, length))
                if i == 0 or not self.structure[i - 1][j]:
                    length = 0
                    while i + length < self.height and self.structure[i + length][j]:
                        length += 1
                    if length > 1:
                        self.variables.add(Variable(i, j, Variable.DOWN, length))

        self.overlaps = {}
        for x in self.variables:
            for y in self.variables:
                if x == y:
                    continue
                common = x.cells & y.cells
                if common:
                    cell = next(iter(common))
                    self.overlaps[x, y] = (
                        x.ordered_cells().index(cell),
                        y.ordered_cells().index(cell)
                    )
                else:
                    self.overlaps[x, y] = None

    def neighbors(self, var):
        return {
            other for other in self.variables
            if other != var and self.overlaps[var, other] is not None
        }
