"""Minesweeper game model and logical AI."""
import random


class Minesweeper:
    def __init__(self, height=8, width=8, mines=8):
        if not all(isinstance(v, int) for v in (height, width, mines)):
            raise TypeError("Height, width, and mines must be integers.")
        if height <= 0 or width <= 0 or not 0 <= mines <= height * width:
            raise ValueError("Invalid board dimensions or mine count.")
        self.height, self.width = height, width
        self.mines = set(random.sample(
            [(r, c) for r in range(height) for c in range(width)], mines
        ))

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
        if not isinstance(count, int) or not 0 <= count <= len(self.cells):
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

    def mark_safe(self, cell):
        self.cells.discard(cell)


class MinesweeperAI:
    def __init__(self, height=8, width=8):
        if height <= 0 or width <= 0:
            raise ValueError("Board dimensions must be positive.")
        self.height, self.width = height, width
        self.moves_made = set()
        self.mines = set()
        self.safes = set()
        self.knowledge = []

    def _valid_cell(self, cell):
        return (
            isinstance(cell, tuple) and len(cell) == 2
            and all(isinstance(x, int) for x in cell)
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
        if not self._valid_cell(cell) or not isinstance(count, int) or not 0 <= count <= 8:
            raise ValueError("Invalid cell or nearby-mine count.")
        if cell in self.moves_made:
            return

        self.moves_made.add(cell)
        self.mark_safe(cell)
        neighbors = set()
        adjusted_count = count

        for r in range(cell[0] - 1, cell[0] + 2):
            for c in range(cell[1] - 1, cell[1] + 2):
                neighbor = (r, c)
                if neighbor == cell or not self._valid_cell(neighbor):
                    continue
                if neighbor in self.mines:
                    adjusted_count -= 1
                elif neighbor not in self.safes:
                    neighbors.add(neighbor)

        if adjusted_count < 0 or adjusted_count > len(neighbors):
            raise ValueError("Contradictory Minesweeper knowledge.")
        if neighbors:
            self.knowledge.append(Sentence(neighbors, adjusted_count))
        self._infer()

    def _infer(self):
        while True:
            before = (
                len(self.mines), len(self.safes), len(self.knowledge),
                tuple(sorted((tuple(sorted(s.cells)), s.count) for s in self.knowledge))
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
                    difference = Sentence(b.cells - a.cells, b.count - a.count)
                    if difference.cells and difference not in self.knowledge and difference not in new_sentences:
                        new_sentences.append(difference)

            if new_sentences:
                self.knowledge.extend(new_sentences)

            after = (
                len(self.mines), len(self.safes), len(self.knowledge),
                tuple(sorted((tuple(sorted(s.cells)), s.count) for s in self.knowledge))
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
