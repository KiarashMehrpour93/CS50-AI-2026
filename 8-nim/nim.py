"""Nim game and Q-learning agent."""
import random


class Nim:
    def __init__(self, initial=None):
        if initial is None:
            initial = [1, 3, 5, 7]
        if not initial or any(not isinstance(p, int) or p < 0 for p in initial):
            raise ValueError("Initial piles must be a non-empty list of non-negative integers.")
        self.piles = list(initial)
        self.player = 0
        self.winner = None

    @staticmethod
    def available_actions(piles):
        return {
            (i, count)
            for i, pile in enumerate(piles)
            for count in range(1, pile + 1)
        }

    def switch_player(self):
        self.player = 1 - self.player

    def move(self, action):
        if self.winner is not None:
            raise ValueError("The game is already over.")
        if (
            not isinstance(action, tuple) or len(action) != 2
            or action not in self.available_actions(self.piles)
        ):
            raise ValueError("Invalid move.")
        pile, count = action
        self.piles[pile] -= count
        if all(value == 0 for value in self.piles):
            self.winner = self.player
        self.switch_player()


class NimAI:
    def __init__(self, alpha=0.5, epsilon=0.1):
        if not 0 <= alpha <= 1 or not 0 <= epsilon <= 1:
            raise ValueError("Alpha and epsilon must be between zero and one.")
        self.q = {}
        self.alpha = alpha
        self.epsilon = epsilon

    def get_q_value(self, state, action):
        return self.q.get((tuple(state), action), 0)

    def update_q_value(self, state, action, old_q, reward, future_rewards):
        self.q[(tuple(state), action)] = old_q + self.alpha * (
            reward + future_rewards - old_q
        )

    def best_future_reward(self, state):
        actions = Nim.available_actions(state)
        if not actions:
            return 0
        return max(self.get_q_value(state, action) for action in actions)

    def choose_action(self, state, epsilon=True):
        actions = sorted(Nim.available_actions(state))
        if not actions:
            return None
        if epsilon and random.random() < self.epsilon:
            return random.choice(actions)
        best = max(self.get_q_value(state, action) for action in actions)
        return min(action for action in actions if self.get_q_value(state, action) == best)

    def update(self, old_state, action, new_state, reward):
        old_q = self.get_q_value(old_state, action)
        future_rewards = self.best_future_reward(new_state)
        self.update_q_value(old_state, action, old_q, reward, future_rewards)


def train(n=10000):
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Training games must be a positive integer.")
    ai = NimAI()
    for _ in range(n):
        game = Nim()
        last = {0: [], 1: []}
        while game.winner is None:
            state = game.piles[:]
            player = game.player
            action = ai.choose_action(state)
            last[player].append((state, action))
            game.move(action)

            if game.winner is not None:
                ai.update(state, action, game.piles, -1)
                for previous_state, previous_action in last[1 - player]:
                    ai.update(previous_state, previous_action, game.piles, 1)
            elif last[1 - player]:
                previous_state, previous_action = last[1 - player][-1]
                ai.update(previous_state, previous_action, game.piles, 0)
    return ai


if __name__ == "__main__":
    agent = train()
    print("Training complete. Example action:", agent.choose_action([1, 3, 5, 7], epsilon=False))
