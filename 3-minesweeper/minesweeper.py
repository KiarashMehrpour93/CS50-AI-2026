"""Minesweeper game model and logical AI."""
import random


class Minesweeper:
    def __init__(self, height=8, width=8, mines=8):
        if not all(isinstance(v, int) and not isinstance(v, bool) for v in (height, width, mines)):
            raise TypeError("Height, width, and mines must be integers.")
        if height <= 0 or width <= 0 or not 0 <= mines <= height * width:
            raise ValueError("Invalid board dimensions or mine count.")
        self.height, self.width = height, width
        self.mines = set(random.sample(
            [(r, c) for r in range(height) for c in range(width)], mines
        ))
        # Kept for compatibility with the official Pygame runner.
        self.board = [
            [(r, c) in self.mines for c in range(width)]
            for r in range(height)
        ]

    def is_mine(self, cell):
        return cell in self.mines

    def nearby_mines(self, cell):
        r, c = cell
        return sum(
            (r + i, c + j) in self.mines
            for i in (-1, 0, 1)
            for j in (-1, 0, 1)
            if (i, j) != (0, 0)
            and 0 <= r + i < self.height
            and 0 <= c + j < self.width
        )

    def won(self, moves):
        return self.mines == self.mines.intersection(moves)


class Sentence:
    def __init__(self, cells, count):
        self.cells = set(cells)
        if not isinstance(count, int) or isinstance(count, bool) or not 0 <= count <= len(self.cells):
            raise ValueError("Sentence count must be between zero and cell count.")
        self.count = count

    def __eq__(self, other):
        return isinstance(other, Sentence) and self.cells == other.cells and self.count == other.count

    def __str__(self):
        return f"{self.cells} = {self.count}"

    def __repr__(self):
        return f"Sentence({self.cells!r}, {self.count})"

    def known_mines(self):
        return self.cells.copy() if self.cells and self.count == len(self.cells) else set()

    def known_safes(self):
        return self.cells.copy() if self.count == 0 else set()

    def mark_mine(self, cell):
        if cell in self.cells:
            self.cells.remove(cell)
            self.count -= 1
            if self.count < 0:
                raise ValueError("Contradictory sentence: more mines marked than allowed.")

    def mark_safe(self, cell):
        if cell in self.cells:
            self.cells.remove(cell)
            if self.count > len(self.cells):
                raise ValueError("Contradictory sentence: too few cells remain for its mine count.")


class MinesweeperAI:
    def __init__(self, height=8, width=8):
        if not isinstance(height, int) or not isinstance(width, int) or height <= 0 or width <= 0:
            raise ValueError("Board dimensions must be positive integers.")
        self.height, self.width = height, width
        self.moves_made = set()
        self.mines = set()
        self.safes = set()
        self.knowledge = []

    def _valid_cell(self, cell):
        return (
            isinstance(cell, tuple) and len(cell) == 2
            and all(isinstance(x, int) and not isinstance(x, bool) for x in cell)
            and 0 <= cell[0] < self.height and 0 <= cell[1] < self.width
        )

    def mark_mine(self, cell):
        if cell in self.mines:
            return
        if cell in self.safes:
            raise ValueError("A cell cannot be both a mine and safe.")
        self.mines.add(cell)
        for sentence in self.knowledge:
            sentence.mark_mine(cell)

    def mark_safe(self, cell):
        if cell in self.safes:
            return
        if cell in self.mines:
            raise ValueError("A cell cannot be both a mine and safe.")
        self.safes.add(cell)
        for sentence in self.knowledge:
            sentence.mark_safe(cell)

    def add_knowledge(self, cell, count):
        if not self._valid_cell(cell):
            raise ValueError("Invalid cell.")
        if not isinstance(count, int) or isinstance(count, bool) or not 0 <= count <= 8:
            raise ValueError("Nearby-mine count must be an integer from 0 to 8.")
        if cell in self.moves_made:
            return

        neighbors = {
            (r, c)
            for r in range(cell[0] - 1, cell[0] + 2)
            for c in range(cell[1] - 1, cell[1] + 2)
            if (r, c) != cell and self._valid_cell((r, c))
        }
        if count > len(neighbors):
            raise ValueError("Nearby-mine count is impossible for this cell.")

        adjusted_count = count - len(neighbors & self.mines)
        unknown_neighbors = neighbors - self.mines - self.safes
        if not 0 <= adjusted_count <= len(unknown_neighbors):
            raise ValueError("Contradictory Minesweeper knowledge.")

        self.moves_made.add(cell)
        self.mark_safe(cell)
        if unknown_neighbors:
            self.knowledge.append(Sentence(unknown_neighbors, adjusted_count))
        self._infer()

    def _infer(self):
        while True:
            before = (
                frozenset(self.mines),
                frozenset(self.safes),
                frozenset((frozenset(s.cells), s.count) for s in self.knowledge)
            )

            for sentence in list(self.knowledge):
                for cell in sentence.known_mines():
                    self.mark_mine(cell)
                for cell in sentence.known_safes():
                    self.mark_safe(cell)

            self.knowledge = [s for s in self.knowledge if s.cells]
            new_sentences = []
            for a in self.knowledge:
                for b in self.knowledge:
                    if a is b or not a.cells < b.cells:
                        continue
                    difference_cells = b.cells - a.cells
                    difference_count = b.count - a.count
                    candidate = Sentence(difference_cells, difference_count)
                    if candidate.cells and candidate not in self.knowledge and candidate not in new_sentences:
                        new_sentences.append(candidate)

            self.knowledge.extend(new_sentences)
            after = (
                frozenset(self.mines),
                frozenset(self.safes),
                frozenset((frozenset(s.cells), s.count) for s in self.knowledge)
            )
            if after == before:
                break

    def make_safe_move(self):
        choices = self.safes - self.moves_made
        return sorted(choices)[0] if choices else None

    def make_random_move(self):
        choices = {
            (r, c) for r in range(self.height) for c in range(self.width)
        } - self.moves_made - self.mines
        return random.choice(sorted(choices)) if choices else None
