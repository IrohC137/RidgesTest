import unittest
import sys
import os
from unittest.mock import patch, mock_open
from io import StringIO

# Add the directory containing compare_hands.py to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the main module
import compare_hands


class TestCompareHands(unittest.TestCase):

    def test_high_card_vs_high_card(self):
        """Test high card vs high card - highest card wins"""
        hand1 = "As Kd"
        hand2 = "Qh Jc"
        board = "2c 3d 4h 5s 7c"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")

    def test_pair_vs_high_card(self):
        """Test pair vs high card - pair wins"""
        hand1 = "As Ad"
        hand2 = "Kd Qh"
        board = "2c 3d 4h 5s 7c"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")

    def test_two_pair_vs_pair(self):
        """Test two pair vs pair - two pair wins"""
        hand1 = "As Ad"
        hand2 = "Kd Kh"
        board = "2c 2d 4h 5s 7c"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")  # Aces and twos vs kings and twos - aces win

    def test_three_of_a_kind_vs_two_pair(self):
        """Test three of a kind vs two pair - three of a kind wins"""
        hand1 = "As Ac"
        hand2 = "Kd Qh"
        board = "Ad 2d 2h 5s 7c"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")

    def test_straight_vs_three_of_a_kind(self):
        """Test straight vs three of a kind - straight wins"""
        hand1 = "As 2d"
        hand2 = "Kd Kh"
        board = "3d 4h 5s 5c 7c"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")  # A-2-3-4-5 straight vs three 5s

    def test_flush_vs_straight(self):
        """Test flush vs straight - flush wins"""
        hand1 = "Ah 2h"
        hand2 = "Kd Qh"
        board = "3h 4h 5s 5c 7h"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")  # Flush to h vs straight

    def test_full_house_vs_flush(self):
        """Test full house vs flush - full house wins"""
        hand1 = "As Ac"
        hand2 = "Kd 2d"
        board = "Ad 2h 2c 5c 7h"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")  # Full house (Aces full) vs flush

    def test_four_of_a_kind_vs_full_house(self):
        """Test four of a kind vs full house - four of a kind wins"""
        hand1 = "As Ac"
        hand2 = "Kd Kh"
        board = "Ad Ah 2c 5c 7h"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")  # Four Aces vs Kings full of Aces

    def test_straight_flush_vs_four_of_a_kind(self):
        """Test straight flush vs four of a kind - straight flush wins"""
        hand1 = "Ah 2h"
        hand2 = "Kd Kh"
        board = "3h 4h 5h 5c 7d"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")  # Straight flush to h vs four 5s

    def test_royal_flush_vs_straight_flush(self):
        """Test royal flush vs straight flush - royal flush wins"""
        hand1 = "Ah Kh"
        hand2 = "9h 8h"
        board = "Qh Jh Th 5c 7d"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")  # Royal flush vs straight flush

    def test_tie_high_card(self):
        """Test tie with high card"""
        hand1 = "As Kd"
        hand2 = "Ah Kc"
        board = "2c 3d 4h 5s 7c"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Tie")

    def test_tie_pair(self):
        """Test tie with pair"""
        hand1 = "As Ad"
        hand2 = "Ah Ac"
        board = "2c 3d 4h 5s 7c"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Tie")

    def test_tie_two_pair(self):
        """Test tie with two pair"""
        hand1 = "As Ad"
        hand2 = "Ah Ac"
        board = "2c 2d 4h 5s 7c"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Tie")

    def test_tie_straight(self):
        """Test tie with straight"""
        hand1 = "As 2d"
        hand2 = "Ah 2c"
        board = "3d 4h 5s 6c 7c"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Tie")

    def test_tie_flush(self):
        """Test tie with flush"""
        hand1 = "Ah Kh"
        hand2 = "Ad Kd"
        board = "3h 4h 5h 6h 7h"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Tie")  # Both have same flush (A high)

    def test_hand2_wins(self):
        """Test case where hand2 wins"""
        hand1 = "2c 3d"
        hand2 = "As Ad"
        board = "4h 5s 7c 8d 9h"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 2 wins")  # Pair of aces vs high card

    def test_parse_hand_valid(self):
        """Test parsing a valid hand"""
        hand_str = "As Kd"
        cards = compare_hands.parse_hand(hand_str)
        self.assertEqual(len(cards), 2)
        self.assertIn(('A', 's'), cards)
        self.assertIn(('K', 'd'), cards)

    def test_parse_hand_invalid(self):
        """Test parsing an invalid hand"""
        hand_str = "Invalid"
        with self.assertRaises(ValueError):
            compare_hands.parse_hand(hand_str)

    def test_parse_board_valid(self):
        """Test parsing a valid board"""
        board_str = "2c 3d 4h 5s 7c"
        cards = compare_hands.parse_board(board_str)
        self.assertEqual(len(cards), 5)
        self.assertIn(('2', 'c'), cards)
        self.assertIn(('3', 'd'), cards)
        self.assertIn(('4', 'h'), cards)
        self.assertIn(('5', 's'), cards)
        self.assertIn(('7', 'c'), cards)

    def test_parse_board_invalid(self):
        """Test parsing an invalid board"""
        board_str = "Invalid"
        with self.assertRaises(ValueError):
            compare_hands.parse_board(board_str)

    def test_best_hand_high_card(self):
        """Test best hand selection - high card"""
        hand = [('A', 's'), ('K', 'd')]
        board = [('2', 'c'), ('3', 'd'), ('7', 'h'), ('8', 's'), ('9', 'c')]
        best = compare_hands.get_best_hand(hand, board)
        self.assertEqual(best[0], "High Card")

    def test_best_hand_pair(self):
        """Test best hand selection - pair"""
        hand = [('A', 's'), ('A', 'd')]
        board = [('2', 'c'), ('3', 'd'), ('7', 'h'), ('8', 's'), ('9', 'c')]
        best = compare_hands.get_best_hand(hand, board)
        self.assertEqual(best[0], "Pair")

    def test_best_hand_two_pair(self):
        """Test best hand selection - two pair"""
        hand = [('A', 's'), ('A', 'd')]
        board = [('2', 'c'), ('2', 'd'), ('4', 'h'), ('5', 's'), ('7', 'c')]
        best = compare_hands.get_best_hand(hand, board)
        self.assertEqual(best[0], "Two Pair")

    def test_best_hand_three_of_a_kind(self):
        """Test best hand selection - three of a kind"""
        hand = [('A', 's'), ('A', 'd')]
        board = [('A', 'c'), ('2', 'd'), ('4', 'h'), ('5', 's'), ('7', 'c')]
        best = compare_hands.get_best_hand(hand, board)
        self.assertEqual(best[0], "Three of a Kind")

    def test_best_hand_straight(self):
        """Test best hand selection - straight"""
        hand = [('A', 's'), ('2', 'd')]
        board = [('3', 'c'), ('4', 'd'), ('5', 'h'), ('6', 's'), ('7', 'c')]
        best = compare_hands.get_best_hand(hand, board)
        self.assertEqual(best[0], "Straight")

    def test_best_hand_flush(self):
        """Test best hand selection - flush"""
        hand = [('A', 'h'), ('K', 'h')]
        board = [('3', 'h'), ('7', 'h'), ('8', 'h'), ('6', 's'), ('9', 'c')]
        best = compare_hands.get_best_hand(hand, board)
        self.assertEqual(best[0], "Flush")

    def test_best_hand_full_house(self):
        """Test best hand selection - full house"""
        hand = [('A', 's'), ('A', 'd')]
        board = [('A', 'c'), ('2', 'd'), ('2', 'h'), ('5', 's'), ('7', 'c')]
        best = compare_hands.get_best_hand(hand, board)
        self.assertEqual(best[0], "Full House")

    def test_best_hand_four_of_a_kind(self):
        """Test best hand selection - four of a kind"""
        hand = [('A', 's'), ('A', 'd')]
        board = [('A', 'c'), ('A', 'h'), ('2', 'h'), ('5', 's'), ('7', 'c')]
        best = compare_hands.get_best_hand(hand, board)
        self.assertEqual(best[0], "Four of a Kind")

    def test_best_hand_straight_flush(self):
        """Test best hand selection - straight flush"""
        hand = [('A', 'h'), ('2', 'h')]
        board = [('3', 'h'), ('4', 'h'), ('5', 'h'), ('6', 's'), ('7', 'c')]
        best = compare_hands.get_best_hand(hand, board)
        # This is actually a flush, not a straight flush
        # Let's create a real straight flush
        hand = [('6', 'h'), ('7', 'h')]
        board = [('3', 'h'), ('4', 'h'), ('5', 'h'), ('8', 'h'), ('9', 'c')]
        best = compare_hands.get_best_hand(hand, board)
        self.assertEqual(best[0], "Straight Flush")

    def test_evaluate_same_hand_values(self):
        """Test evaluating hands with same type but different high cards"""
        hand1 = "As Ks"  # Pair of Aces, K kicker
        hand2 = "Kd Qd"  # Pair of Kings, Q kicker
        board = "Ah Kh 2c 3d 4h"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Hand 1 wins")  # Pair of aces beats pair of kings

    def test_evaluate_same_hand_same_values(self):
        """Test evaluating identical hands"""
        hand1 = "As Ks"
        hand2 = "Ad Kd"
        board = "Ah Kh 2c 3d 4h"
        result = compare_hands.evaluate_hands(hand1, hand2, board)
        self.assertEqual(result, "Tie")  # Both have two pair Aces and Kings


if __name__ == "__main__":
    unittest.main()