import random
from itertools import product

from QuartoGame import quarto_state


class P2():
    def __init__(self, board, available_pieces):
        self.pieces = [(i, j, k, l) for i in range(2) for j in range(2) for k in range(2) for l in range(2)]  # All 16 pieces
        self.board = board # Include piece indices. 0:empty / 1~16:piece
        self.available_pieces = available_pieces # Currently available pieces in a tuple type (e.g. (1, 0, 1, 0))

        if len(available_pieces) == 16:
            quarto_state.reset()

    def select_piece(self):
        # Make your own algorithm here
        action = random.choice(self.available_pieces)
        quarto_state.move(action)
        print(action)
        return action

    def place_piece(self, selected_place):
        # Available locations to place the piece
        available_locs = [(row, col) for row, col in product(range(4), range(4)) if self.board[row][col]==0]

        # Make your own algorithm here

        action = random.choice(available_locs)
        quarto_state.move(action)
        print(action)
        return action