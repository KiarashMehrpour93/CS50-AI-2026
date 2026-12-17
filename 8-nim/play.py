"""Play Nim against a Q-learning agent."""
from nim import Nim, train

def main():
    print("Training the AI...")
    ai = train(5000)
    game = Nim()
    print("You are player 0; AI is player 1.")
    while game.winner is None:
        print("\nPiles:", game.piles)
        if game.player == 0:
            try:
                pile, count = map(int, input("Pile and count: ").split())
                game.move((pile, count))
            except (ValueError, TypeError):
                print("Invalid move. Enter two integers."); continue
        else:
            action = ai.choose_action(game.piles, epsilon=False)
            print(f"AI removes {action[1]} from pile {action[0]}.")
            game.move(action)
    print(f"Player {game.winner} wins!")

if __name__ == "__main__":
    main()
