import board 

from config import WHITE, BLACK, PAWN, KNIGHT, BISHOP, ROOK, QUEEN, KING, POS_TABLES, PIECE_TYPES

EVAL_FACTOR = 2 # relational value between 

PIECE_VALUES = {
    PAWN: 100,
    KNIGHT: 300,
    BISHOP: 350,
    ROOK: 500,
    QUEEN: 1000,
    KING: 0  # can't be captured anyways
}


MATERIAL_VALUES = [
    PIECE_VALUES[piece_type]
    for piece_type in range(PIECE_TYPES)
]

EVAL_TABLES = [
    [
        [
            MATERIAL_VALUES[piece_type]
            + POS_TABLES[color][piece_type][square] * EVAL_FACTOR
            for square in range(64)
        ]
        for piece_type in range(PIECE_TYPES)
    ]
    for color in (WHITE, BLACK)
]

def evaluate(chessboard):
    mat_scores = [0,0] # assumes [WHITE, BLACK]
    pos_scores = [0,0]
    for color in [WHITE, BLACK]:
        """ Using basic material evaluation """
        # material values after Turing
        # assumes [PAWN, KNIGHT, BISHOP, ROOK, QUEEN]
        mat_vals = [100, 300, 350, 500, 1000, 10000] 
        for piece_type in [PAWN, KNIGHT, BISHOP, ROOK, QUEEN, KING]:
            for piece in board.iter_bits(chessboard.pieces[color][piece_type]):
                mat_scores[color] += mat_vals[piece_type]

                """ Positional tables """
                pos_scores[color] += POS_TABLES[color][piece_type][piece]
    
    # combine scores
    cum_score = (mat_scores[0] - mat_scores[1]) + (pos_scores[0] - pos_scores[1]) * EVAL_FACTOR
    return cum_score

def evaluate2(state):
    score = 0

    for color in (WHITE, BLACK):
        sign = 1 if color == WHITE else -1

        for piece_type, material in PIECE_VALUES.items():
            pieces = state.pieces[color][piece_type]

            while pieces:
                square = (pieces & -pieces).bit_length() - 1
                pieces &= pieces - 1

                positional = POS_TABLES[color][piece_type][square]

                score += sign * (
                    material + positional * EVAL_FACTOR
                )

    return score


def evaluate3(state):
    """ more efficient evaluate2, using pre-calculated look-up table EVAL_TABLES """
    score = 0

    for color in (WHITE, BLACK):
        sign = 1 if color == WHITE else -1

        for piece_type in range(PIECE_TYPES):
            bitboard = state.pieces[color][piece_type]
            table = EVAL_TABLES[color][piece_type]

            while bitboard:
                bit = bitboard & -bitboard
                square = bit.bit_length() - 1
                bitboard ^= bit

                score += sign * table[square]

    return score


if __name__ == "__main__":
    chessboard = board.MagicBitBoard()
    chessboard.remove_piece(53)
    print(chessboard)

    # Print initial position
    chessboard.print_board()
    print(evaluate2(chessboard))