"""Train a Q-learning agent to play Nim."""
import random
class Nim:
    def __init__(self, initial=[1,3,5,7]):
        self.piles=initial[:]; self.player=0; self.winner=None
    @staticmethod
    def available_actions(piles):
        return {(i,count) for i,pile in enumerate(piles) for count in range(1,pile+1)}
    def switch_player(self): self.player=1-self.player
    def move(self, action):
        pile,count=action
        if self.winner is not None or action not in self.available_actions(self.piles): raise ValueError("Invalid move")
        self.piles[pile]-=count
        if all(p==0 for p in self.piles): self.winner=self.player
        self.switch_player()

class NimAI:
    def __init__(self, alpha=0.5, epsilon=0.1):
        self.q={}; self.alpha=alpha; self.epsilon=epsilon
    def get_q_value(self,state,action): return self.q.get((tuple(state),action),0)
    def update_q_value(self,state,action,old_q,reward,future_rewards):
        self.q[(tuple(state),action)] = old_q + self.alpha*(reward+future_rewards-old_q)
    def best_future_reward(self,state):
        actions=Nim.available_actions(state)
        return max((self.get_q_value(state,a) for a in actions),default=0)
    def choose_action(self,state,epsilon=True):
        actions=sorted(Nim.available_actions(state))
        if not actions: return None
        if epsilon and random.random()<self.epsilon: return random.choice(actions)
        return max(actions,key=lambda a:(self.get_q_value(state,a),-a[0],-a[1]))
    def update(self,old_state,action,new_state,reward):
        old=self.get_q_value(old_state,action)
        future=self.best_future_reward(new_state)
        self.update_q_value(old_state,action,old,reward,future)
def train(n=10000):
    ai=NimAI()
    for _ in range(n):
        game=Nim(); last={0:[],1:[]}
        while game.winner is None:
            state=game.piles[:]; player=game.player
            action=ai.choose_action(state)
            last[player].append((state,action))
            game.move(action)
            if game.winner is not None:
                ai.update(state,action,game.piles,-1)
                for s,a in last[1-player]: ai.update(s,a,game.piles,1)
            elif last[1-player]:
                s,a=last[1-player][-1]; ai.update(s,a,game.piles,0)
    return ai
if __name__=="__main__":
    agent=train()
    print("Training complete. Try actions:", agent.choose_action([1,3,5,7],epsilon=False))
