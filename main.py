import random

# Core card game functions
def create_deck():
    """Create a standard deck of 52 cards."""
    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    deck = [(rank, suit) for suit in suits for rank in ranks]
    return deck

def shuffle_deck(deck):
    """Shuffle the deck in place."""
    random.shuffle(deck)

def deal_cards(deck):
    """Deal 7 cards to each of two players.
    
    Args:
        deck: List of cards to deal from
        
    Returns:
        tuple: (player1_hand, player2_hand)
        
    Raises:
        ValueError: If there are not enough cards to deal
    """
    if len(deck) < 14:
        raise ValueError("Not enough cards to deal 7 cards to each player")
    
    player1_hand = deck[:7]
    player2_hand = deck[7:14]
    
    # Remove dealt cards from deck
    del deck[:14]
    
    return player1_hand, player2_hand

# UI components - only imported when needed
class CardGameUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Card Shuffling and Dealing Game")
        self.root.geometry("800x600")
        
        self.deck = []
        self.player1_hand = []
        self.player2_hand = []
        self.current_player = 1
        
        self.setup_ui()
        
    def setup_ui(self):
        """Set up the user interface."""
        try:
            import tkinter as tk
            from tkinter import ttk
        except ImportError:
            print("Tkinter is not available. UI cannot be displayed.")
            return
        
        # Title
        title_label = tk.Label(self.root, text="Card Shuffling and Dealing Game", 
                              font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Deck area
        self.deck_frame = tk.Frame(self.root)
        self.deck_frame.pack(pady=20)
        
        self.deck_button = tk.Button(self.deck_frame, text="📚 Deck (Click to Shuffle & Deal)",
                                    font=("Arial", 12), width=20, height=3,
                                    command=self.shuffle_and_deal,
                                    bg="lightblue", relief=tk.RAISED, bd=3)
        self.deck_button.pack()
        
        self.deck_count_label = tk.Label(self.deck_frame, text="Cards in deck: 0",
                                        font=("Arial", 10))
        self.deck_count_label.pack()
        
        # Player areas
        players_frame = tk.Frame(self.root)
        players_frame.pack(pady=20, fill=tk.BOTH, expand=True)
        
        # Player 1 area
        self.player1_frame = tk.LabelFrame(players_frame, text="Player 1", 
                                          font=("Arial", 12, "bold"),
                                          bg="lightgreen" if self.current_player == 1 else "lightgray")
        self.player1_frame.pack(side=tk.LEFT, padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        self.player1_cards_label = tk.Label(self.player1_frame, text="Cards: 0",
                                           font=("Arial", 10), bg=self.player1_frame["bg"])
        self.player1_cards_label.pack(pady=5)
        
        self.player1_hand_frame = tk.Frame(self.player1_frame, bg=self.player1_frame["bg"])
        self.player1_hand_frame.pack(pady=5, fill=tk.BOTH, expand=True)
        
        # Player 2 area
        self.player2_frame = tk.LabelFrame(players_frame, text="Player 2", 
                                          font=("Arial", 12, "bold"),
                                          bg="lightgray" if self.current_player == 1 else "lightgreen")
        self.player2_frame.pack(side=tk.RIGHT, padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        self.player2_cards_label = tk.Label(self.player2_frame, text="Cards: 0",
                                           font=("Arial", 10), bg=self.player2_frame["bg"])
        self.player2_cards_label.pack(pady=5)
        
        self.player2_hand_frame = tk.Frame(self.player2_frame, bg=self.player2_frame["bg"])
        self.player2_hand_frame.pack(pady=5, fill=tk.BOTH, expand=True)
        
        # Control buttons
        control_frame = tk.Frame(self.root)
        control_frame.pack(pady=10)
        
        self.switch_player_button = tk.Button(control_frame, text="Switch Player",
                                            command=self.switch_player,
                                            font=("Arial", 10))
        self.switch_player_button.pack(side=tk.LEFT, padx=5)
        
        self.new_game_button = tk.Button(control_frame, text="New Game",
                                       command=self.new_game,
                                       font=("Arial", 10))
        self.new_game_button.pack(side=tk.LEFT, padx=5)
        
        # Status label
        self.status_label = tk.Label(self.root, text="Click the deck to start a new game!",
                                    font=("Arial", 10), fg="blue")
        self.status_label.pack(pady=5)
        
    def shuffle_and_deal(self):
        """Shuffle the deck and deal cards to players."""
        try:
            # Create and shuffle new deck
            self.deck = create_deck()
            shuffle_deck(self.deck)
            
            # Deal cards
            self.player1_hand, self.player2_hand = deal_cards(self.deck)
            
            # Update UI
            self.update_display()
            self.status_label.config(text="Cards shuffled and dealt successfully!")
            
        except ValueError as e:
            self.status_label.config(text=f"Error: {str(e)}", fg="red")
        except Exception as e:
            self.status_label.config(text=f"Unexpected error: {str(e)}", fg="red")
    
    def switch_player(self):
        """Switch the active player."""
        self.current_player = 2 if self.current_player == 1 else 1
        self.update_player_display()
        self.status_label.config(text=f"Switched to Player {self.current_player}")
    
    def new_game(self):
        """Start a new game."""
        self.deck = []
        self.player1_hand = []
        self.player2_hand = []
        self.current_player = 1
        self.update_display()
        self.status_label.config(text="Click the deck to start a new game!")
    
    def update_display(self):
        """Update the entire display."""
        # Update deck count
        self.deck_count_label.config(text=f"Cards in deck: {len(self.deck)}")
        
        # Update player displays
        self.update_player_display()
    
    def update_player_display(self):
        """Update player hand displays."""
        try:
            import tkinter as tk
        except ImportError:
            return
        
        # Update player 1
        self.player1_cards_label.config(text=f"Cards: {len(self.player1_hand)}")
        
        # Clear previous cards
        for widget in self.player1_hand_frame.winfo_children():
            widget.destroy()
        
        # Show cards if current player is player 1
        if self.current_player == 1:
            for i, card in enumerate(self.player1_hand):
                card_label = tk.Label(self.player1_hand_frame, 
                                    text=f"{card[0]} of {card[1]}",
                                    font=("Arial", 9),
                                    bg="white", relief=tk.RAISED, bd=1,
                                    padx=5, pady=2)
                card_label.grid(row=i//4, column=i%4, padx=2, pady=2)
        else:
            hidden_label = tk.Label(self.player1_hand_frame, 
                                  text="Cards hidden",
                                  font=("Arial", 10),
                                  bg=self.player1_frame["bg"])
            hidden_label.pack()
        
        # Update player 2
        self.player2_cards_label.config(text=f"Cards: {len(self.player2_hand)}")
        
        # Clear previous cards
        for widget in self.player2_hand_frame.winfo_children():
            widget.destroy()
        
        # Show cards if current player is player 2
        if self.current_player == 2:
            for i, card in enumerate(self.player2_hand):
                card_label = tk.Label(self.player2_hand_frame, 
                                    text=f"{card[0]} of {card[1]}",
                                    font=("Arial", 9),
                                    bg="white", relief=tk.RAISED, bd=1,
                                    padx=5, pady=2)
                card_label.grid(row=i//4, column=i%4, padx=2, pady=2)
        else:
            hidden_label = tk.Label(self.player2_hand_frame, 
                                  text="Cards hidden",
                                  font=("Arial", 10),
                                  bg=self.player2_frame["bg"])
            hidden_label.pack()
        
        # Update frame backgrounds to show active player
        if self.current_player == 1:
            self.player1_frame.config(bg="lightgreen")
            self.player2_frame.config(bg="lightgray")
        else:
            self.player1_frame.config(bg="lightgray")
            self.player2_frame.config(bg="lightgreen")
        
        # Update label backgrounds
        for widget in self.player1_frame.winfo_children():
            if isinstance(widget, tk.Label):
                widget.config(bg=self.player1_frame["bg"])
        
        for widget in self.player2_frame.winfo_children():
            if isinstance(widget, tk.Label):
                widget.config(bg=self.player2_frame["bg"])

def main():
    """Main function to run the card game application."""
    try:
        import tkinter as tk
        root = tk.Tk()
        app = CardGameUI(root)
        root.mainloop()
    except ImportError:
        print("Tkinter is not available. Running in headless mode.")
        # Demonstrate core functionality
        print("Demonstrating core card game functionality:")
        deck = create_deck()
        print(f"Created deck with {len(deck)} cards")
        
        shuffle_deck(deck)
        print("Deck shuffled")
        
        player1_hand, player2_hand = deal_cards(deck)
        print(f"Dealt cards - Player 1: {len(player1_hand)} cards, Player 2: {len(player2_hand)} cards")
        print(f"Cards remaining in deck: {len(deck)}")
        
        print("\nPlayer 1 hand:")
        for card in player1_hand:
            print(f"  {card[0]} of {card[1]}")
        
        print("\nPlayer 2 hand:")
        for card in player2_hand:
            print(f"  {card[0]} of {card[1]}")

if __name__ == "__main__":
    main()