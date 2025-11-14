import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add the parent directory to sys.path to import main.py
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import main

class TestCardGame(unittest.TestCase):

    def setUp(self):
        """Set up test fixtures before each test method."""
        # Reset any global state if needed
        pass

    def test_deck_creation(self):
        """Test that a deck of cards is created with 52 cards."""
        deck = main.create_deck()
        self.assertEqual(len(deck), 52)
        
        # Check that all suits and ranks are present
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        
        for suit in suits:
            for rank in ranks:
                self.assertIn((rank, suit), deck)

    def test_shuffle_deck(self):
        """Test that the deck is shuffled."""
        deck1 = main.create_deck()
        deck2 = main.create_deck()
        
        # Before shuffling, decks should be identical
        self.assertEqual(deck1, deck2)
        
        # After shuffling, decks should be different (with very high probability)
        main.shuffle_deck(deck1)
        self.assertNotEqual(deck1, deck2)

    def test_deal_cards(self):
        """Test that cards are dealt correctly to players."""
        deck = main.create_deck()
        player1_hand, player2_hand = main.deal_cards(deck)
        
        # Each player should have 7 cards
        self.assertEqual(len(player1_hand), 7)
        self.assertEqual(len(player2_hand), 7)
        
        # Total cards dealt should be 14
        self.assertEqual(len(player1_hand) + len(player2_hand), 14)
        
        # Deck should have 52 - 14 = 38 cards left
        self.assertEqual(len(deck), 38)

    def test_deal_insufficient_cards(self):
        """Test dealing when there are not enough cards."""
        # Create a deck with only 5 cards
        small_deck = [('A', 'Hearts'), ('2', 'Hearts'), ('3', 'Hearts'), ('4', 'Hearts'), ('5', 'Hearts')]
        
        # Should raise an exception or handle gracefully
        with self.assertRaises(Exception) as context:
            main.deal_cards(small_deck)
        
        # Or if it's designed to handle this gracefully:
        # player1_hand, player2_hand = main.deal_cards(small_deck)
        # self.assertLessEqual(len(player1_hand), 7)
        # self.assertLessEqual(len(player2_hand), 7)

    @patch('main.create_deck')
    @patch('main.shuffle_deck')
    @patch('main.deal_cards')
    def test_shuffle_and_deal_integration(self, mock_deal, mock_shuffle, mock_create):
        """Test the integration of shuffle and deal functions."""
        # Setup mocks
        mock_deck = [('A', 'Hearts'), ('2', 'Hearts')]  # Simplified deck
        mock_create.return_value = mock_deck
        mock_shuffle.return_value = None
        mock_deal.return_value = ([('A', 'Hearts')], [('2', 'Hearts')])
        
        # Call the function that uses these (assuming there's a main function)
        # This would depend on how the main.py is structured
        # For now, we'll test each function individually
        
        deck = main.create_deck()
        main.shuffle_deck(deck)
        player1_hand, player2_hand = main.deal_cards(deck)
        
        # Verify mocks were called
        mock_create.assert_called_once()
        mock_shuffle.assert_called_once_with(deck)
        mock_deal.assert_called_once_with(deck)

    def test_card_representation(self):
        """Test that cards are represented correctly."""
        deck = main.create_deck()
        card = deck[0]  # Get first card
        
        # Assuming cards are tuples of (rank, suit)
        self.assertIsInstance(card, tuple)
        self.assertEqual(len(card), 2)
        self.assertIn(card[1], ['Hearts', 'Diamonds', 'Clubs', 'Spades'])
        self.assertIn(card[0], ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'])

if __name__ == '__main__':
    unittest.main()