from TicTacToe import TicTacToe

game = TicTacToe()

def data():
    print(game)
    print("allowed: " + str(game.allowed_moves()))
    print("win: " + str(game.has_winner()))
    print("draw: " + str(game.is_draw()))
    print("history: " + str(game.cellsHistory))
    print("nextPlayer: " + str(game.nextPlayer))

def to_play(n):
    game.play(n)
    data()

to_play(2)
to_play(0)
to_play(4)
to_play(1)
to_play(6)
