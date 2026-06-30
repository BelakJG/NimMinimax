from functools import cache

@cache
def minimax(turn, piles):
    if sum(piles) == 0:
        return 1 if turn == 0 else -1

    possible_moves = []
    for i in range(len(piles)):
        for num_to_remove in range(1, piles[i] + 1):
            new_move = list(piles)
            new_move[i] -= num_to_remove
            possible_moves.append(new_move)

    move_scores = []
    for move in possible_moves:
        score = minimax((turn + 1) % 2, tuple(move))
        if (turn == 0 and score == 1) or (turn == 1 and score == -1):
            return score
        move_scores.append(score)

    return max(move_scores) if turn == 0 else min(move_scores)

def find_best(turn, piles):
    possible_moves = []
    for i in range(len(piles)):
        for num_to_remove in range(1, piles[i] + 1):
            new_move = piles.copy()
            new_move[i] -= num_to_remove
            possible_moves.append(new_move)

    move_scores = []
    for move in possible_moves:
        move_scores.append(minimax((turn + 1) % 2, tuple(move)))
    return possible_moves[move_scores.index(max(move_scores) if turn == 0 else min(move_scores))]

def display_best(original_pile, new_pile):
    for i in range(len(original_pile)):
        if original_pile[i] != new_pile[i]:
            print(f"Your best move is to remove {abs(original_pile[i] - new_pile[i])} from pile {i + 1}")

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    piles = [1,3,5,7]

    while sum(piles) >= 1:
        print(f"\nCurrent piles are {piles}\n")
        new_pile = find_best(0, piles)
        display_best(piles, new_pile)
        print(f"Piles after best move: {new_pile}\n")
        piles = new_pile
        index = int(input("What pile did your opponent remove from?: ")) - 1
        num = int(input("How many sticks did they remove?: "))
        piles[index] -= num
