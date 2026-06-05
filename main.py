class Piece:
    def __init__(self, color, name):
        self.color = color  # 'white' or 'black'
        self.name = name    # 'P', 'R', 'N', 'B', 'Q', 'K'

    def __repr__(self):
        # This makes it easy to print and read the board in the console
        # e.g., 'wP' for White Pawn, 'bR' for Black Rook
        return f"{self.color[0]}{self.name}"


class GameState:
    def __init__(self):
        # Initialize an 8x8 grid filled with None (empty spaces)
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.white_to_move = True
        
        # Setup the initial board pieces
        self.setup_starting_board()

    def setup_starting_board(self):
        # 1. Place Pawns
        for col in range(8):
            self.board[1][col] = Piece('black', 'P')
            self.board[6][col] = Piece('white', 'P')

        # 2. Place Back Ranks (Rooks, Knights, Bishops, Queens, Kings)
        row_order = ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']
        for col, piece_name in enumerate(row_order):
            self.board[0][col] = Piece('black', piece_name)
            self.board[7][col] = Piece('white', piece_name)

    def print_board(self):
        """Helper function to cleanly visualize the grid in your terminal"""
        for row in self.board:
            # Replace None with '--' for empty squares so it aligns perfectly
            print([str(piece) if piece else '--' for row_item in row])


# Quick test to make sure it initializes properly:
if __name__ == "__main__":
    game = GameState()
    game.print_board()