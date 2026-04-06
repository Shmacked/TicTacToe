import TTT as ttt
import tree_ai as ta
import NN.load as nn

print("Loading AI...")
ais = dict({
    "tree": ta.ai_tree(),
    "nn": nn.load_model("models/model.pth")
})
print("AI loaded!")

my_game = ttt.ttt()
game = True
game_menu = True

def menu():
    option = 0
    while int(option) < 5:
        status = True
        print("Game Menu:")
        print("Change a player to 'computer' to play turn on the computer.")
        print("By default, Player 2 is set to 'computer'.")
        print("1: Change Player 1 Name")
        print("2: Change Player 2 name")
        print("3: Switch starting players")
        print("4: Change AI type")
        print("5: Start Game")
        print("6: Quit Game")
        option = input(":: ")
        if int(option) == 1:
            my_game.player1 = str(input("Player 1 name: ")).strip()
            my_game.turn = my_game.player1
        elif int(option) == 2:
            my_game.player2 = str(input("Player 2 name: ")).strip()
            my_game.next_turn = my_game.player2
        elif int(option) == 3:
            my_game.player_switch()
        elif int(option) == 4:
            print("1: Tree AI")
            print("2: Neural Network")
            ai_type = input("AI type: ")
            if ai_type == "1":
                my_game.ai_type = "tree"
                my_game.ai = ais["tree"]
            elif ai_type == "2":
                my_game.ai_type = "nn"
                my_game.ai = ais["nn"]
            else:
                print("Invalid AI type!")
        elif int(option) == 5:
            status = True
            my_game.change_board([0, 0, 0, 0, 0, 0, 0, 0, 0])
        elif int(option) == 6:
            status = False
        else:
            option = 0
            print(option, "is not a valid option!")
    return status

game = menu()
while game:
    #my_game.player2 = "Player 2"
    #my_game.change_board([0, 0, 2, 0, 1, 1, 1, 0, 2])
    #my_game.display_board()
    while my_game.gameover() is False:
        if my_game.gameover() is False and my_game.turn != "computer":
            print("1|2|3")
            print("------")
            print("4|5|6")
            print("------")
            print("7|8|9")
            print(my_game.ai.best_move(my_game, board=my_game.board))
            user_move = int(input("Where to move? ")) - 1
            print(1, my_game.gameover(), my_game.turn, user_move)
            my_game.place_checker(int(user_move))
            my_game.display_board()
            print("\n")
        if my_game.gameover() is False and my_game.turn == "computer":
            move = int(my_game.ai.best_move(my_game, board=my_game.board))
            print(f"AI move: {move}")
            my_game.place_checker(move)
            my_game.display_board()
            print("\n")
    my_game.place_checker(1)
    print("Game History: ", my_game.game_history)
    game = menu()
