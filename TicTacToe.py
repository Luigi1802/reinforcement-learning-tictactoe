class TicTacToe:
    def __init__(self):
        self.grid = ["","","","","","","","",""]
        self.nextPlayer = "X"

    def __str__(self):
        displayGrid = [cell if cell != "" else "•" for cell in self.grid]
        displayString = "- - - - - - -\n"
        displayString += "|  " + "  ".join(displayGrid[0:3]) + "  |\n"
        displayString += "|  " + "  ".join(displayGrid[3:6]) + "  |\n"
        displayString += "|  " + "  ".join(displayGrid[6:]) + "  |\n"
        displayString += "- - - - - - -"
        return displayString

    def play(self, cell):
        assert 0 <= cell <= 8, "Invalid cell number."
        assert self.grid[cell] == "", "The cell is already occupied"
        self.grid[cell] = self.nextPlayer
        if self.nextPlayer == "X":
            self.nextPlayer = "O"
        else:
            self.nextPlayer = "X"

    def has_winner(self):
        win = False
        lastPlayer = "O" if self.nextPlayer == "X" else "X"
        # horizontal win
        if (all(cell == lastPlayer for cell in self.grid[0:3]) or
            all(cell == lastPlayer for cell in self.grid[3:6]) or
            all(cell == lastPlayer for cell in self.grid[6:])):
            win = True
        # vertical win
        elif (all(cell == lastPlayer for cell in self.grid[0::3]) or
              all(cell == lastPlayer for cell in self.grid[1::3]) or
              all(cell == lastPlayer for cell in self.grid[2::3])):
            win = True
        # diagonal win
        elif (all(cell == lastPlayer for cell in self.grid[0::4]) or
              all(cell == lastPlayer for cell in self.grid[8::-4])):
            win = True
        return win
