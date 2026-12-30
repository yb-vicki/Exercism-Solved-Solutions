import unittest
from io import StringIO
from unittest.mock import patch

from tic_tac_toe import play_game, winner


class TicTacToeTests(unittest.TestCase):
    def test_horizontal_win(self):
        self.assertEqual(winner(["X", "X", "X", " ", "O", " ", "O", " ", " "]), "X")

    def test_diagonal_win(self):
        self.assertEqual(winner(["O", "X", "X", " ", "O", " ", "X", " ", "O"]), "O")

    def test_incomplete_line_is_not_a_win(self):
        self.assertIsNone(winner(["X", "X", " ", "O", " ", " ", " ", " ", " "]))

    def test_game_reports_winner_after_valid_moves(self):
        output = StringIO()
        with patch("builtins.input", side_effect=["1", "4", "2", "5", "3"]), \
                patch("sys.stdout", output):
            play_game()
        self.assertIn("Player X wins!", output.getvalue())


if __name__ == "__main__":
    unittest.main()
