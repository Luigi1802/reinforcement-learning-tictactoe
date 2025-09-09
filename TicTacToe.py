class TicTacToe:
    def __init__(self):
        self.grid = ["","","","","","","","",""]
        self.nextPlayer = "X"
        self.cellsHistory = []

    def __str__(self):
        display_grid = [cell if cell != "" else "•" for cell in self.grid]
        display_string = "- - - - - - -\n"
        display_string += "|  " + "  ".join(display_grid[0:3]) + "  |\n"
        display_string += "|  " + "  ".join(display_grid[3:6]) + "  |\n"
        display_string += "|  " + "  ".join(display_grid[6:]) + "  |\n"
        display_string += "- - - - - - -"
        return display_string

    def play(self, cell):
        assert 0 <= cell <= 8, "Invalid cell number."
        assert self.grid[cell] == "", "The cell is already occupied."
        self.grid[cell] = self.nextPlayer
        self.cellsHistory.append({"player":self.nextPlayer, "cell": cell})
        if self.nextPlayer == "X":
            self.nextPlayer = "O"
        else:
            self.nextPlayer = "X"

    def has_winner(self):
        win = False
        last_player = "O" if self.nextPlayer == "X" else "X"
        # horizontal win
        if (all(cell == last_player for cell in self.grid[0:3]) or
            all(cell == last_player for cell in self.grid[3:6]) or
            all(cell == last_player for cell in self.grid[6:])):
            win = True
        # vertical win
        elif (all(cell == last_player for cell in self.grid[0::3]) or
              all(cell == last_player for cell in self.grid[1::3]) or
              all(cell == last_player for cell in self.grid[2::3])):
            win = True
        # diagonal win
        elif (all(cell == last_player for cell in self.grid[0::4]) or
              all(cell == last_player for cell in self.grid[6:1:-2])):
            win = True
        return win

    def is_draw(self):
        return self.has_winner() == False and "" not in self.grid

    def reset(self):
        self.grid = ["", "", "", "", "", "", "", "", ""]
        self.nextPlayer = "X"

    def undo(self):
        assert len(self.cellsHistory) > 0, "All cells are empty."
        last_move = self.cellsHistory.pop()
        self.grid[last_move["cell"]] = ""
        if last_move["player"] == "X":
            self.nextPlayer = "O"
        else:
            self.nextPlayer = "X"

    def allowed_moves(self):
        valid_moves = []
        for cell_number in range(len(self.grid)):
            if self.grid[cell_number] == "":
                valid_moves.append(cell_number)
        return valid_moves
