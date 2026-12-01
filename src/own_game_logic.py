
"""Game logic using own ChessBoard class."""

from board import MagicBitBoard
import search
from config import WHITE, BLACK


class ChessGame:
    def __init__(self):
        self.board = MagicBitBoard()

    def human_move(self, user_move):
        if self.board.side_to_move != WHITE:
            return False, "It is not your turn."

        # Find the corresponding Move object
        legal_moves = self.board.get_legal_moves()

        move = next(
            (m for m in legal_moves if str(m) == user_move),
            None
        )

        if move is None:
            return False, "Illegal move."

        self.board.push_move(move)

        return True, move

    def engine_move(self):
        """Ask the engine for a move and apply it."""
        if self.is_game_over():
            raise RuntimeError("The game is already over.")

        # history of moves
        _, best_move = search.alpha_beta(self.board, 3)

        self.board.push_move(best_move)

        return best_move

    def is_game_over(self):
        """Detect checkmate or stalemate."""
        return not self.board.get_legal_moves()

    def game_result(self):
        """Return the result and reason, or None if the game continues."""
        if not self.is_game_over():
            return None

        if self.board.is_in_check(self.board.side_to_move):
            if self.board.side_to_move == WHITE:
                return "0-1", "CHECKMATE"
            else:
                return "1-0", "CHECKMATE"

        return "1/2-1/2", "STALEMATE"

    def current_turn(self):
        return (
            "White"
            if self.board.side_to_move == WHITE
            else "Black"
        )