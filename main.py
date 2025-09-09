import random

from TicTacToe import TicTacToe

def find_winning_move(tictactoe_game):
    # check if game has ended
    assert tictactoe_game.has_winner() == False, "Game already won."
    # check valid moves
    allowed_moves = tictactoe_game.allowed_moves()
    assert len(allowed_moves) > 0, "No free cell to play."
    # check if a valid moves creates win
    for move in allowed_moves:
        tictactoe_game.play(move)
        win = tictactoe_game.has_winner()
        if win:
            tictactoe_game.undo()
            return move
        else:
            tictactoe_game.undo()
    return -1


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
    winning_move = find_winning_move(tictactoe_game)
    if winning_move != -1:
        tictactoe_game.play(winning_move)
        return
    allowed_moves = tictactoe_game.allowed_moves()
    # check if there are valid moves making the opponent win
    for move in allowed_moves:
        tictactoe_game.play(move)
        opponent_winning_move = find_winning_move(tictactoe_game)

        tictactoe_game.undo()
        if opponent_winning_move != -1:
            # play the move where the opponent can't play his winning move
            tictactoe_game.play(opponent_winning_move)
            return
    # else, play random move
    opponent_random(tictactoe_game)

game = TicTacToe()

opponent_random(game)
print(game)
print(game.nextPlayer)
opponent_next(game)
print(game)
print(game.nextPlayer)
opponent_random(game)
print(game)
print(game.nextPlayer)
opponent_next(game)
print(game)
print(game.nextPlayer)
opponent_random(game)
print(game)
print(game.nextPlayer)
opponent_next(game)
print(game)
print(game.nextPlayer)
