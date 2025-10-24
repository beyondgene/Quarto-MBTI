import random

from Node import MCTSNode
from Quarto import QuartoState

def mcts_search(state, iterations=1000):
    root = MCTSNode(state)

    for _ in range(iterations):
        node = root
        while not node.state.is_terminal() and node.is_fully_expanded():
            node = node.select_child()

        if not node.state.is_terminal():
            node = node.expand()

        result = rollout(node.state)

        while node is not None:
            node.update(result)
            result = 1 - result  # Flip the result for the opponent
            node = node.parent

    return max(root.children, key=lambda c: c.visits).action

def rollout(state):
    while not state.is_terminal():
        action = rollout_policy(state)
        state = state.move(action)
    return 1 if state.check_win() else 0

def rollout_policy(state):
    # Simple heuristic: prefer actions that form a line if possible
    legal_actions = state.get_legal_actions()
    for action in legal_actions:
        next_state = state.move(action)
        if next_state.check_win():
            return action
    return random.choice(legal_actions)

class QuartoGame:
    def __init__(self):
        self.state = QuartoState()

    def find_action(self):
        action = mcts_search(self.state, 799)
        return action

    def move(self, action):
        self.state = self.state.move(action)

    def reset(self):
        self.state = QuartoState()

quarto_state = QuartoGame()