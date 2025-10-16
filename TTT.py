class ttt:
    def __init__(self, player1="player1", player2="computer", board=[0, 0, 0, 0, 0, 0, 0, 0, 0], pl1=1, GoM=True, ai_type="tree", ai_res=None):
        self.player1 = ""
        self.player2 = ""
        self.pl1 = pl1
        if self.pl1 == 1:
            self.player1 = player1
            self.player2 = player2
        else:
            self.player1 = player2
            self.player2 = player1
        self.board = list(board)
        self.turn = player1
        self.next_turn = player2
        self.turn_counter = 0
        self.winner = ""
        # game over messages
        self.gom = GoM
        self.game_history = []
        self.ai = None
        self.ai_type = ai_type
        if self.player1 == "computer" or self.player2 == "computer":
            if self.ai_type == "tree":
                self.ai = ai_res

    def player_switch(self):
        hold = self.player1
        self.player1 = self.player2
        self.player2 = hold
        self.turn = self.player1
        self.next_turn = self.player2

    def change_turn(self):
        if self.turn == self.player1:
            self.turn = self.player2
            self.next_turn = self.player1
        else:
            self.turn = self.player1
            self.next_turn = self.player2
        self.turn_counter += 1

    def place_checker(self, where):
        #print(where, self.gameover())
        if self.gameover() is False:
            if self.board[where] == 0:
                self.game_history.append(int(where) + 1)
                if self.player1 != self.player2:
                    if self.turn == self.player1:
                        self.board[where] = 1
                    else:
                        self.board[where] = 2
                else:
                    if self.turn_counter % 2 == 0:
                        self.board[where] = 1
                    else:
                        self.board[where] = 2

                # if self.turn_counter > 4:
                #     self.check_winner()
                self.check_winner()
                if not self.gameover():
                    self.change_turn()
            else:
                print(f"{where + 1} has already been played!")
        else:
            if self.gom:
                if self.winner != "tie":
                    print("Game over! " + self.winner + " won!")
                else:
                    print("Game over! Game ended in a tie!")
        self.check_winner()

    def available_slots(self):
        arr = []
        for i in range(0, len(self.board)):
            if self.board[i] == 0:
                arr.append(i)
        return arr

    def check_winner(self):
        self.winner = ""
        if self.count_zeros() == 0:
            self.winner = "tie"
        #if self.turn_counter >= 9:
        #    self.winner = "tie"
        if self.board[0] == self.board[4] and self.board[4] == self.board[8] and self.board[0] != 0:
            self.winner = self.turn
        elif self.board[2] == self.board[4] and self.board[4] == self.board[6] and self.board[2] != 0:
            self.winner = self.turn
        else:
            for i in range(0, 3):
                if self.board[3 * i] == self.board[3 * i + 1] and self.board[3 * i + 1] == self.board[3 * i + 2] and self.board[3 * i] != 0:
                    self.winner = self.turn
                if self.board[i] == self.board[i + 3] and self.board[i + 3] == self.board[i + 6] and self.board[i] != 0:
                    self.winner = self.turn

    def gameover(self):
        if self.winner == "":
            return False
        else:
            return True


    def count_zeros(self):
        zeros = 0
        for each in self.board:
            if each == 0:
                zeros += 1
        return zeros

    def __determine_turn(self):
        zeros = self.count_zeros()
        self.turn_counter = len(self.board) - zeros
        if zeros % 2 == 0:
            self.turn = self.player2
            self.next_turn = self.player1
        else:
            self.turn = self.player1
            self.next_turn = self.player2

    def change_board(self, board):
        self.board = list(board)
        self.__determine_turn()
        self.game_history = list()
        self.check_winner()

    def computer_move(self):
        if self.ai_type == "tree":
            self.ai.best_move(self.board)

    def display_board(self, board=None):
        if board is None:
            board = self.board
        x1 = " " if board[0] == 0 else ("X" if board[0] == 1 else "O")
        x2 = " " if board[1] == 0 else ("X" if board[1] == 1 else "O")
        x3 = " " if board[2] == 0 else ("X" if board[2] == 1 else "O")
        x4 = " " if board[3] == 0 else ("X" if board[3] == 1 else "O")
        x5 = " " if board[4] == 0 else ("X" if board[4] == 1 else "O")
        x6 = " " if board[5] == 0 else ("X" if board[5] == 1 else "O")
        x7 = " " if board[6] == 0 else ("X" if board[6] == 1 else "O")
        x8 = " " if board[7] == 0 else ("X" if board[7] == 1 else "O")
        x9 = " " if board[8] == 0 else ("X" if board[8] == 1 else "O")
        print("" + x1 + "|" + x2 + "|" + x3)
        print("------")
        print("" + x4 + "|" + x5 + "|" + x6)
        print("------")
        print("" + x7 + "|" + x8 + "|" + x9)