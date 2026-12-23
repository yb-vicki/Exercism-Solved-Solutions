import unittest

from black_jack import (
    can_double_down,
    can_split_pairs,
    higher_card,
    is_blackjack,
    value_of_ace,
    value_of_card,
)


class BlackJackTests(unittest.TestCase):
    def test_value_of_card(self):
        self.assertEqual(value_of_card("A"), 1)
        self.assertEqual(value_of_card("K"), 10)
        self.assertEqual(value_of_card("7"), 7)

    def test_higher_card_returns_both_cards_when_values_tie(self):
        self.assertEqual(higher_card("10", "K"), ("10", "K"))
        self.assertEqual(higher_card("Q", "8"), "Q")

    def test_value_of_ace_avoids_busting(self):
        self.assertEqual(value_of_ace("8", "2"), 11)
        self.assertEqual(value_of_ace("9", "2"), 1)
        self.assertEqual(value_of_ace("A", "2"), 1)

    def test_is_blackjack_requires_an_ace_and_a_ten_value_card(self):
        self.assertTrue(is_blackjack("A", "K"))
        self.assertFalse(is_blackjack("10", "K"))
        self.assertFalse(is_blackjack("A", "A"))

    def test_can_split_equal_value_cards(self):
        self.assertTrue(can_split_pairs("J", "K"))
        self.assertFalse(can_split_pairs("8", "9"))

    def test_can_double_down_on_totals_of_nine_through_eleven(self):
        self.assertTrue(can_double_down("4", "5"))
        self.assertTrue(can_double_down("6", "5"))
        self.assertFalse(can_double_down("8", "5"))


if __name__ == "__main__":
    unittest.main()
