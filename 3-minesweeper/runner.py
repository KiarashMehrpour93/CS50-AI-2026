"""Console runner for the Minesweeper game model."""
from minesweeper import Minesweeper

def show(game, revealed, reveal_mines=False):
    print("\n   " + " ".join(f"{c:2}" for c in range(game.width)))
    for r in range(game.height):
        row = []
        for c in range(game.width):
            cell = (r, c)
            if cell in revealed:
                row.append(" *" if game.is_mine(cell) else f" {game.nearby_mines(cell)}")
            elif reveal_mines and game.is_mine(cell):
                row.append(" *")
            else:
                row.append(" .")
        print(f"{r:2} " + " ".join(row))

def main():
    h = w = 8
    mine_count = 8
    game = Minesweeper(h, w, mine_count)
    revealed = set()
    print("Minesweeper: enter row and column (0-7).")
    while len(revealed) < h * w - mine_count:
        show(game, revealed)
        try:
            r, c = map(int, input("Cell: ").split())
            if not (0 <= r < h and 0 <= c < w): raise ValueError
            cell = (r, c)
            if cell in revealed:
                print("Already revealed."); continue
        except ValueError:
            print("Enter two valid coordinates, e.g. 3 4."); continue
        if game.is_mine(cell):
            show(game, revealed | {cell}, reveal_mines=True)
            print("You hit a mine. Game over.")
            return
        revealed.add(cell)
        print(f"Nearby mines: {game.nearby_mines(cell)}")
    show(game, revealed)
    print("You won!")

if __name__ == "__main__":
    main()
