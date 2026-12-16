"""Minesweeper game and knowledge-based AI."""
import random

class Minesweeper:
    def __init__(self, height=8, width=8, mines=8):
        self.height, self.width = height, width
        self.mines = set()
        while len(self.mines) < mines:
            self.mines.add((random.randrange(height), random.randrange(width)))
    def is_mine(self, cell): return cell in self.mines
    def nearby_mines(self, cell):
        r, c = cell
        return sum((r+i, c+j) in self.mines for i in (-1,0,1) for j in (-1,0,1)
                   if (i or j) and 0 <= r+i < self.height and 0 <= c+j < self.width)
    def won(self, moves): return self.mines == self.mines.intersection(moves)

class Sentence:
    def __init__(self, cells, count): self.cells, self.count = set(cells), count
    def __eq__(self, other): return self.cells == other.cells and self.count == other.count
    def __str__(self): return f"{self.cells} = {self.count}"
    def known_mines(self): return self.cells.copy() if self.cells and self.count == len(self.cells) else set()
    def known_safes(self): return self.cells.copy() if self.count == 0 else set()
    def mark_mine(self, cell):
        if cell in self.cells: self.cells.remove(cell); self.count -= 1
    def mark_safe(self, cell): self.cells.discard(cell)

class MinesweeperAI:
    def __init__(self, height=8, width=8):
        self.height, self.width = height, width
        self.moves_made, self.mines, self.safes, self.knowledge = set(), set(), set(), []
    def mark_mine(self, cell):
        self.mines.add(cell)
        for s in self.knowledge: s.mark_mine(cell)
    def mark_safe(self, cell):
        self.safes.add(cell)
        for s in self.knowledge: s.mark_safe(cell)
    def add_knowledge(self, cell, count):
        self.moves_made.add(cell); self.mark_safe(cell)
        neighbors = set()
        r, c = cell
        for i in range(r-1, r+2):
            for j in range(c-1, c+2):
                n = (i,j)
                if 0 <= i < self.height and 0 <= j < self.width and n != cell and n not in self.safes:
                    if n in self.mines: count -= 1
                    else: neighbors.add(n)
        if neighbors: self.knowledge.append(Sentence(neighbors, count))
        self._infer()
    def _infer(self):
        changed = True
        while changed:
            changed = False
            for s in list(self.knowledge):
                for m in s.known_mines(): self.mark_mine(m); changed = True
                for safe in s.known_safes(): self.mark_safe(safe); changed = True
            self.knowledge = [s for s in self.knowledge if s.cells]
            new = []
            for a in self.knowledge:
                for b in self.knowledge:
                    if a is not b and a.cells < b.cells:
                        diff = Sentence(b.cells-a.cells, b.count-a.count)
                        if diff not in self.knowledge and diff not in new: new.append(diff)
            if new: self.knowledge.extend(new); changed = True
    def make_safe_move(self):
        choices = self.safes - self.moves_made
        return sorted(choices)[0] if choices else None
    def make_random_move(self):
        choices = {(i,j) for i in range(self.height) for j in range(self.width)} - self.moves_made - self.mines
        return random.choice(sorted(choices)) if choices else None
