import argparse
import sys
from collections import Counter

# Card ranks in order from lowest to highest
RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', 'T', 'J', 'Q', 'K', 'A']
RANK_VALUES = {rank: i for i, rank in enumerate(RANKS)}

# Hand rankings from lowest to highest
HAND_RANKINGS = {
    'high_card': 0,
    'pair': 1,
    'two_pair': 2,
    'three_of_a_kind': 3,
    'straight': 4,
    'flush': 5,
    'full_house': 6,
    'four_of_a_kind': 7,
    'straight_flush': 8,
    'royal_flush': 9
}

def parse_cards(card_string):
    """Parse a string of cards into a list of tuples (rank, suit)"""
    # Edge Case: Empty or None card string
    if not card_string:
        return []
    
    cards = card_string.strip().split()
    parsed_cards = []
    
    # Edge Case: Invalid card format
    for card in cards:
        if len(card) < 2:
            raise ValueError(f"Invalid card format: {card}")
        
        rank = card[:-1].upper()
        suit = card[-1].lower()
        
        # Edge Case: Invalid rank or suit
        if rank not in RANKS or suit not in ['c', 'd', 'h', 's']:
            raise ValueError(f"Invalid card: {card}")
            
        parsed_cards.append((rank, suit))
    
    # Edge Case: Incorrect number of cards
    if len(parsed_cards) != 2:
        raise ValueError(f"Hand must contain exactly 2 cards, got {len(parsed_cards)}")
        
    return parsed_cards

def get_best_hand(hand, board):
    """Get the best 5-card poker hand from hand and board cards"""
    cards = hand + board
    # Edge Case: Not enough cards
    if len(cards) < 5:
        raise ValueError("Need at least 5 cards to form a poker hand")
    
    # Generate all possible 5-card combinations from 7 cards
    from itertools import combinations
    best_rank = -1
    best_hand = None
    
    for combo in combinations(cards, 5):
        rank, hand_value = evaluate_hand(list(combo))
        if rank > best_rank or (rank == best_rank and hand_value > get_hand_value(best_hand)):
            best_rank = rank
            best_hand = combo
    
    # Convert rank to hand name string
    hand_names = {
        0: "High Card",
        1: "Pair",
        2: "Two Pair",
        3: "Three of a Kind",
        4: "Straight",
        5: "Flush",
        6: "Full House",
        7: "Four of a Kind",
        8: "Straight Flush",
        9: "Royal Flush"
    }
    
    return hand_names[best_rank], best_hand

def evaluate_hand(hand):
    """Evaluate a 5-card poker hand and return its rank and value"""
    # Edge Case: Incorrect hand size
    if len(hand) != 5:
        raise ValueError("Poker hand must contain exactly 5 cards")
    
    ranks = [card[0] for card in hand]
    suits = [card[1] for card in hand]
    
    rank_counts = Counter(ranks)
    suit_counts = Counter(suits)
    
    # Check for flush
    is_flush = len(suit_counts) == 1
    
    # Check for straight
    sorted_ranks = sorted([RANK_VALUES[rank] for rank in ranks])
    is_straight = all(sorted_ranks[i] + 1 == sorted_ranks[i+1] for i in range(4))
    
    # Handle wheel straight (A-2-3-4-5)
    if sorted_ranks == [0, 1, 2, 3, 12]:  # 2,3,4,5,A
        is_straight = True
        sorted_ranks = [-1, 0, 1, 2, 3]  # Treat Ace as -1 for sorting purposes
    
    # Check for royal flush
    if is_straight and is_flush and sorted_ranks[4] == 12:  # Ace high straight
        return HAND_RANKINGS['royal_flush'], sorted_ranks
    
    # Check for straight flush
    if is_straight and is_flush:
        return HAND_RANKINGS['straight_flush'], sorted_ranks
    
    # Check for four of a kind
    if 4 in rank_counts.values():
        four_kind_rank = [rank for rank, count in rank_counts.items() if count == 4][0]
        kicker_rank = [rank for rank, count in rank_counts.items() if count == 1][0]
        return HAND_RANKINGS['four_of_a_kind'], [RANK_VALUES[four_kind_rank], RANK_VALUES[kicker_rank]]
    
    # Check for full house
    if 3 in rank_counts.values() and 2 in rank_counts.values():
        three_kind_rank = [rank for rank, count in rank_counts.items() if count == 3][0]
        pair_rank = [rank for rank, count in rank_counts.items() if count == 2][0]
        return HAND_RANKINGS['full_house'], [RANK_VALUES[three_kind_rank], RANK_VALUES[pair_rank]]
    
    # Check for flush
    if is_flush:
        sorted_ranks = sorted([RANK_VALUES[rank] for rank in ranks], reverse=True)
        return HAND_RANKINGS['flush'], sorted_ranks
    
    # Check for straight
    if is_straight:
        return HAND_RANKINGS['straight'], sorted_ranks
    
    # Check for three of a kind
    if 3 in rank_counts.values():
        three_kind_rank = [rank for rank, count in rank_counts.items() if count == 3][0]
        kicker_ranks = sorted([RANK_VALUES[rank] for rank, count in rank_counts.items() if count == 1], reverse=True)
        return HAND_RANKINGS['three_of_a_kind'], [RANK_VALUES[three_kind_rank]] + kicker_ranks
    
    # Check for two pair
    if list(rank_counts.values()).count(2) == 2:
        pair_ranks = sorted([RANK_VALUES[rank] for rank, count in rank_counts.items() if count == 2], reverse=True)
        kicker_rank = [RANK_VALUES[rank] for rank, count in rank_counts.items() if count == 1][0]
        return HAND_RANKINGS['two_pair'], pair_ranks + [kicker_rank]
    
    # Check for pair
    if 2 in rank_counts.values():
        pair_rank = [RANK_VALUES[rank] for rank, count in rank_counts.items() if count == 2][0]
        kicker_ranks = sorted([RANK_VALUES[rank] for rank, count in rank_counts.items() if count == 1], reverse=True)
        return HAND_RANKINGS['pair'], [pair_rank] + kicker_ranks
    
    # High card
    sorted_ranks = sorted([RANK_VALUES[rank] for rank in ranks], reverse=True)
    return HAND_RANKINGS['high_card'], sorted_ranks

def get_hand_value(hand):
    """Get a comparable value for a hand"""
    if hand is None:
        return []
    return evaluate_hand(hand)[1]

def parse_hand(hand_string):
    """Parse a hand string into a list of card tuples"""
    return parse_cards(hand_string)

def parse_board(board_string):
    """Parse a board string into a list of card tuples"""
    # Edge Case: Empty or None board string
    if not board_string:
        return []
    
    cards = board_string.strip().split()
    parsed_cards = []
    
    # Edge Case: Invalid card format
    for card in cards:
        if len(card) < 2:
            raise ValueError(f"Invalid card format: {card}")
        
        rank = card[:-1].upper()
        suit = card[-1].lower()
        
        # Edge Case: Invalid rank or suit
        if rank not in RANKS or suit not in ['c', 'd', 'h', 's']:
            raise ValueError(f"Invalid card: {card}")
            
        parsed_cards.append((rank, suit))
    
    # Edge Case: Incorrect number of cards
    if len(parsed_cards) != 5:
        raise ValueError(f"Board must contain exactly 5 cards, got {len(parsed_cards)}")
        
    return parsed_cards

def evaluate_hands(hand1, hand2, board):
    """Evaluate two poker hands with a board and return the result"""
    # Edge Case: Invalid hand or board format
    try:
        cards1 = parse_cards(hand1)
        cards2 = parse_cards(hand2)
        board_cards = parse_board(board) if board else []
    except ValueError as e:
        raise ValueError(f"Invalid card format: {str(e)}")
    
    # Edge Case: Duplicate cards
    all_cards = cards1 + cards2 + board_cards
    if len(all_cards) != len(set(all_cards)):
        raise ValueError("Duplicate cards found")
    
    # Edge Case: Not enough board cards (should be exactly 5)
    if board_cards and len(board_cards) != 5:
        raise ValueError("Board must contain exactly 5 cards")
    
    # Combine hands with board
    combined1 = cards1 + board_cards
    combined2 = cards2 + board_cards
    
    # Get best hands
    rank1, best_hand1 = get_best_hand(cards1, board_cards)
    rank2, best_hand2 = get_best_hand(cards2, board_cards)
    
    # Convert hand names to numeric ranks for comparison
    hand_rank_map = {
        "High Card": 0,
        "Pair": 1,
        "Two Pair": 2,
        "Three of a Kind": 3,
        "Straight": 4,
        "Flush": 5,
        "Full House": 6,
        "Four of a Kind": 7,
        "Straight Flush": 8,
        "Royal Flush": 9
    }
    
    numeric_rank1 = hand_rank_map[rank1]
    numeric_rank2 = hand_rank_map[rank2]
    
    # Compare hand rankings
    if numeric_rank1 > numeric_rank2:
        return "Hand 1 wins"
    elif numeric_rank1 < numeric_rank2:
        return "Hand 2 wins"
    else:
        # Same hand ranking, compare values
        value1 = get_hand_value(best_hand1)
        value2 = get_hand_value(best_hand2)
        
        if value1 > value2:
            return "Hand 1 wins"
        elif value1 < value2:
            return "Hand 2 wins"
        else:
            return "Tie"

def compare_hands(hand1, hand2, board):
    """Compare two poker hands with a board"""
    # Edge Case: Invalid hand or board format
    try:
        cards1 = parse_cards(hand1)
        cards2 = parse_cards(hand2)
        board_cards = parse_cards(board) if board else []
    except ValueError as e:
        raise ValueError(f"Invalid card format: {str(e)}")
    
    # Edge Case: Duplicate cards
    all_cards = cards1 + cards2 + board_cards
    if len(all_cards) != len(set(all_cards)):
        raise ValueError("Duplicate cards found")
    
    # Edge Case: Not enough board cards (should be exactly 5)
    if board_cards and len(board_cards) != 5:
        raise ValueError("Board must contain exactly 5 cards")
    
    # Combine hands with board
    combined1 = cards1 + board_cards
    combined2 = cards2 + board_cards
    
    # Get best hands
    rank1, best_hand1 = get_best_hand(combined1)
    rank2, best_hand2 = get_best_hand(combined2)
    
    # Compare hand rankings
    if rank1 > rank2:
        return 1
    elif rank1 < rank2:
        return 2
    else:
        # Same hand ranking, compare values
        value1 = get_hand_value(best_hand1)
        value2 = get_hand_value(best_hand2)
        
        if value1 > value2:
            return 1
        elif value1 < value2:
            return 2
        else:
            return 0  # Tie

def main():
    parser = argparse.ArgumentParser(description='Compare two poker hands')
    parser.add_argument('--hand1', required=True, help='First player hand (e.g., "Ac Kd")')
    parser.add_argument('--hand2', required=True, help='Second player hand (e.g., "Qh Js")')
    parser.add_argument('--board', help='Board cards (e.g., "2c 3d 4h 5s 6c")')
    
    args = parser.parse_args()
    
    try:
        result = compare_hands(args.hand1, args.hand2, args.board)
        if result == 1:
            print("Hand 1 wins")
        elif result == 2:
            print("Hand 2 wins")
        else:
            print("Tie")
    except ValueError as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()

# Handled Edge Cases: Empty or None card string, Invalid card format, Invalid rank or suit, Incorrect number of cards, Not enough cards, Incorrect hand size, Duplicate cards, Not enough board cards