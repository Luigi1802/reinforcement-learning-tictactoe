import random

from TicTacToe import TicTacToe
from collections import defaultdict

value_function = defaultdict(lambda: 0.5)

def find_winning_moves(tictactoe_game):
    # check if game has ended
    assert tictactoe_game.has_winner() == False, "Game already won."
    # check valid moves
    winning_moves = []
    allowed_moves = tictactoe_game.allowed_moves()
    assert len(allowed_moves) > 0, "No free cell to play."
    # check if a valid moves creates win
    for move in allowed_moves:
        tictactoe_game.play(move)
        win = tictactoe_game.has_winner()
        tictactoe_game.undo()
        if win:
            winning_moves.append(move)
    return winning_moves


def opponent_random(tictactoe_game):
    # check if game has ended
    assert tictactoe_game.has_winner() == False, "Game already won."
    # check valid moves
    allowed_moves = tictactoe_game.allowed_moves()
    assert len(allowed_moves) > 0, "No free cell to play."
    # select random move among valid moves
    random_move = random.randint(0, len(allowed_moves)-1)
    # play random move
    tictactoe_game.play(allowed_moves[random_move])

def opponent_next(tictactoe_game):
    # check if a valid moves creates win
    winning_moves = find_winning_moves(tictactoe_game)
    if len(winning_moves) > 0:
        random_winning_move = random.randint(0, len(winning_moves) - 1)
        tictactoe_game.play(winning_moves[random_winning_move])
        return
    allowed_moves = tictactoe_game.allowed_moves()
    # check if there are valid moves making the opponent win
    for move in allowed_moves:
        tictactoe_game.play(move)
        opponent_winning_moves = find_winning_moves(tictactoe_game)
        tictactoe_game.undo()
        if len(opponent_winning_moves) > 0:
            # play the move where the opponent can't play his winning move
            random_blocking_move = random.randint(0, len(opponent_winning_moves) - 1)
            tictactoe_game.play(opponent_winning_moves[random_blocking_move])
            return
    # else, play random move
    opponent_random(tictactoe_game)

def greedy_move(value_function, tictactoe_game):
    # check if game has ended
    assert tictactoe_game.has_winner() == False, "Game already won."
    # check valid moves
    allowed_moves = tictactoe_game.allowed_moves()
    assert len(allowed_moves) > 0, "No free cell to play."
    # find values for each possible move
    move_values = {}
    for move in allowed_moves:
        tictactoe_game.play(move)
        value = value_function[hash(tictactoe_game)]
        move_values[move] = value
        tictactoe_game.undo()
    # find best value
    max_value = max(move_values.values())
    # get all moves with this value
    best_moves = [m for m, v in move_values.items() if v == max_value]
    # return random best value move
    return random.choice(best_moves)

def play_game(value_function, opponent_play, step):
    game = TicTacToe()
    game.play(greedy_move(value_function, game))
    previous_state = hash(game)
    opponent_play(game)
    while not game.has_winner() and not game.is_draw():
        game.play(greedy_move(value_function, game))
        if random.randint(1,100) > 5:
            # 5% of the time, explore
            value_function[previous_state] = value_function[previous_state] + step * (value_function[hash(game)] - value_function[previous_state])
        previous_state = hash(game)
        if game.has_winner() or game.is_draw():
            break
        opponent_play(game)
        state = hash(game)
    # if win, adjust value function
    if game.cellsHistory[-1]["player"] == "X" and game.has_winner():
        value_function[hash(game)] = 1
    else:
        value_function[hash(game)] = 0
    return game

nb_games = 100000
x_win = 0
o_win = 0
tie = 0
for i in range (nb_games):
    game_iter = play_game(value_function, opponent_random, 0.1)
    if game_iter.is_draw():
        tie += 1
    elif game_iter.cellsHistory[-1]["player"] == "X" and game_iter.has_winner():
        x_win += 1
    elif game_iter.cellsHistory[-1]["player"] == "O" and game_iter.has_winner():
        o_win += 1
print("X wins : ", 100 * x_win / nb_games, "%")
print("O wins : ", 100 * o_win / nb_games, "%")
print("ties : ", 100 * tie / nb_games, "%")