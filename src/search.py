import board
from config import WHITE
from eval import evaluate2
nodes = 0

def order_moves(node, moves):
    def move_score(move):
        captured_piece = node.piece_at(move.to_square)

        if captured_piece is None:
            return 0

        attacker = node.piece_at(move.from_square)
        values = [100, 320, 330, 500, 900, 20000]

        if attacker is None:
            return 0

        attacker_value = values[attacker[1]]
        victim_value = values[captured_piece[1]]
        #prefer capturing good pices with cheap "price"
        return 10 * victim_value - attacker_value

    return sorted(moves, key=move_score, reverse=True)

def alpha_beta(node, depth, alpha = - float('inf'), beta =  float('inf')):  

    global nodes
    nodes += 1

    if depth == 0:
            return evaluate2(node), None
    
    possible_moves = order_moves(node, node.get_legal_moves())
    best_move = None

    #leave node and terminal positions
    if not possible_moves:
        if node.is_in_check(node.side_to_move):
            if node.side_to_move == WHITE:
                return -100000 - depth, None
            return 100000 + depth, None

        return 0, None


    if node.side_to_move == WHITE: #MAX
        best_value = float("-inf")

        for move in possible_moves:
            
            node.push_move(move)
            value, _ = alpha_beta(node, depth - 1, alpha, beta)
            node.pop_move()

            if value > best_value:
                best_value = value
                best_move = move

            alpha = max(alpha, best_value)

            if alpha >= beta:
                break
        
        return best_value, best_move
    
    else:
        best_value = float("inf")
        for move in possible_moves:
        
            node.push_move(move)
            value, _ = alpha_beta(node, depth - 1, alpha, beta)
            node.pop_move()
            
            if value < best_value:
                best_value = value
                best_move = move

            beta = min(beta, best_value)
    
            if beta <= alpha:
                break
        
        return best_value, best_move

if __name__ == "__main__":
    import cProfile
    import pstats
    from board import MagicBitBoard

    position = MagicBitBoard()

    nodes = 0

    profiler = cProfile.Profile()
    profiler.enable()

    score, move = alpha_beta(position, 3)

    profiler.disable()

    print("\n--- Search results ---")
    print("Score:", score)
    print("Best move:", move)
    print("Nodes searched:", nodes)

    stats = pstats.Stats(profiler)
    stats.strip_dirs()

    print("\n--- Top 20 functions by cumulative time ---")
    stats.sort_stats("cumulative").print_stats(20)

    print("\n--- Top 20 functions by own execution time ---")
    stats.sort_stats("tottime").print_stats(20)


"""if __name__ == "__main__":
    import time
    from board import MagicBitBoard

    board = MagicBitBoard()

    nodes = 0
    start = time.time()

    score, move = alpha_beta(board, 5)

    elapsed = time.time() - start

    print("Score:", score)
    print("Best move:", move)
    print("Nodes searched:", nodes)
    print("Time:", round(elapsed, 3), "seconds")
    print("Nodes per second:", round(nodes / elapsed))"""