import math
import random


class MCTSNode:
    def __init__(self, state, parent=None, action=None):
        self.state = state
        self.parent = parent
        self.action = action
        self.children = []
        self.visits = 0
        self.value = 0

    def is_fully_expanded(self):
        return len(self.children) == len(self.state.get_legal_actions())

    def select_child(self):
        return max(self.children, key=lambda c: c.uct_value())

    def expand(self):
        action = random.choice([a for a in self.state.get_legal_actions() if a not in [c.action for c in self.children]])
        child_state = self.state.move(action)
        child = MCTSNode(child_state, self, action)
        self.children.append(child)
        return child

    def update(self, result):
        self.visits += 1
        self.value += result

    def uct_value(self, c=1.4):
        if self.visits == 0:
            return float('inf')
        return self.value / self.visits + c * math.sqrt(math.log(self.parent.visits) / self.visits)