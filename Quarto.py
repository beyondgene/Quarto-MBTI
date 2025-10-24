import random
import math
import itertools

class QuartoState:
    def __init__(self):
        self.board = [[None for _ in range(4)] for _ in range(4)]
        self.pieces = list(itertools.product([0, 1], repeat=4))
        self.current_piece = None

    def is_terminal(self):
        if self.check_win():
            return True
        if len(self.pieces) == 0 and self.current_piece is None:
            return True
        return False

    def _check_line(self, line):
        if None in line:
            return False
        for feature in range(4):
            if all(piece[feature] == line[0][feature] for piece in line):
                return True
        return False

    def check_win(self):
        # 행, 열, 대각선 확인
        for i in range(4):
            # 행 확인
            if self._check_line(self.board[i]):
                return True
            # 열 확인
            if self._check_line([self.board[j][i] for j in range(4)]):
                return True

        # 대각선 확인
        if self._check_line([self.board[i][i] for i in range(4)]):
            return True
        if self._check_line([self.board[i][3 - i] for i in range(4)]):
            return True

        # 2x2 정사각형 확인
        for i in range(3):
            for j in range(3):
                square = [
                    self.board[i][j], self.board[i][j + 1],
                    self.board[i + 1][j], self.board[i + 1][j + 1]
                ]
                if self._check_line(square):
                    return True

        return False


    def get_legal_actions(self):
        if self.current_piece is not None:
            return [(i, j) for i in range(4) for j in range(4) if self.board[i][j] is None]
        else:
            return self.pieces

    def move(self, action):
        new_state = QuartoState()
        new_state.board = [row[:] for row in self.board]
        new_state.pieces = self.pieces[:]
        new_state.current_piece = self.current_piece

        if isinstance(action, tuple) and len(action) == 2:  # Place piece
            i, j = action
            new_state.board[i][j] = new_state.current_piece
            new_state.current_piece = None
        else:  # Select piece
            new_state.current_piece = action
            new_state.pieces.remove(action)

        return new_state