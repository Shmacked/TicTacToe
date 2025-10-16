from random import randint
from TTT import ttt as ttt

class ai_tree_node:
    def __init__(self, parent=None, children=[], board=[]):
        self.parent = parent
        self.children = list(children)
        self.board = board
        self.move = 0
        self.status = ""
        self.evaluation = 0
        self.totals = dict({"win-c": 0, "loss-c": 0, "draw-c": 0})
        self.results = dict({"player1": 0, "player2": 0, "tie": 0, "best_children": [], "win": 0, "lose": 0})


class ai_tree:
    def __init__(self):
        self.game = ttt(player1="player1", player2="player2", ai_type=None, GoM=False)
        self.root = ai_tree_node(board=self.game.board)
        self.construct(self.root)

    def construct(self, currNode):
        if currNode.game.is_finished:
            currNode.parent.children.append(currNode)
            return None

        for i, val in enumerate(currNode.game.board):
            if val == 0:
                board = list(currNode.game.board)
                board[i] = currNode.game.place_checker(i)

    def best_move(self, board_history=None, board=None):
        if board_history is None and board is None:
            print("Error: game board not configured correctly!")
            return None

        if board_history is not None:
            vals = [1, 2, 3, 4, 5, 6, 7, 8, 9]
            bhc = board_history.copy()
            # follow the board history
            moves = self.root
            turn = "player1" if len(vals) % 2 == 0 else "player2"
            while len(bhc) > 0:
                index = vals.index(bhc[0] + 1)
                moves = moves.children[index]
                del bhc[0]
                del vals[index]
            moves = moves.children
            print(moves)

        if board is not None:
            bc = board.copy()
            node = self.root
            turn = 1
            i = 0
            while i < len(bc):
                if turn == bc[i]:
                    j = 0
                    while j < len(node.children):
                        if node.children[j].board[i] == bc[i]:
                            bc[i] = 0
                            node = node.children[j]
                            i = 0
                            j = len(node.parent.children)
                            turn = 1 if turn == 2 else 2
                        else:
                            j += 1
                else:
                    i += 1
            moves = node.children
        turn = "player1" if turn == 1 else "player2"

        wc = 0
        lc = 0

        for k in [[e.evaluation, e.totals, e.results, i] for i, e in enumerate(moves)]:
            total = k[2]["player1"] + k[2]["player2"] + k[2]["tie"]
            k[2]["win"] = round(k[2][turn] / total, 3)
            k[2]["lose"] = round(k[2]["player1" if turn == "player2" else "player2"] / total, 3)
            k[2]["dif"] = round(abs(k[2]["win"] - k[2]["lose"]), 3)
            k[2]["sum"] = round(abs(k[2]["win"] + k[2]["lose"]), 3)
            k[2]["net"] = round(abs(k[2]["sum"] - k[2]["dif"]), 3)
            if k[2]["win"] > k[2]["lose"]:
                wc += 1
            else:
                lc += 1

            print(k)

        eval = "win" if wc > lc else ("lose" if lc > wc else "draw")

        # # mval = [e.evaluation for e in moves]
        # # mval.sort()
        # # mval = mval[-1]
        mvalw = [e.results["win"] for e in moves]
        mvall = [e.results["lose"] for e in moves]
        mvald = [e.results["dif"] for e in moves]
        mvals = [e.results["sum"] for e in moves]
        mvaln = [e.results["net"] for e in moves]
        mvall.sort()
        mvalw.sort()
        mvald.sort()
        mvals.sort()
        mvaln.sort()

        print(eval, turn)
        # Best so far
        # if eval == "win":
        #     candidates = [e for e in moves if e.results["win"] > .5]
        #     if len(candidates) > 0:
        #         candidates.sort(key=lambda x: x.results["win"])
        #         candidates = [candidates[-1]]
        #     else:
        #         mvald = mvald[0]
        #         candidates = [e for e in moves if e.results["dif"] == mvald]
        # elif eval == "lose":
        #     candidates = [e for e in moves if e.results["win"] == 0]
        #     if len(candidates) > 0:
        #         candidates.sort(key=lambda x: x.results["lose"])
        #         candidates = [candidates[0]]
        #     else:
        #         mvald = mvald[0]
        #         candidates = [e for e in moves if e.results["dif"] == mvald]
        # elif eval == "draw":
        #     mvalw = mvalw[-1]
        #     candidates = [e for e in moves if e.results["win"] == mvalw]

        if turn == "player1":
            candidates = [e for e in moves]
            candidates.sort(key=lambda x: x.evaluation)
            mv = candidates[-1].evaluation
            candidates = [e for e in moves if e.evaluation == mv]
            # if eval == "win":
            # elif eval == "lose":
            # elif eval == "draw":
        elif turn == "player2":
            candidates = [e for e in moves if e.evaluation == 1]
            if len(candidates) == 0:
                if eval == "win":
                    candidates = [e for e in moves if e.results["win"] > .5]
                    if len(candidates) == 0:
                        candidates = [e for e in moves]
                        candidates.sort(key=lambda x: x.evaluation)
                        mv = candidates[0].evaluation
                        candidates = [e for e in moves if e.evaluation == mv]
                    else:
                        # candidates.sort(key=lambda x: x.results["win"])
                        # mv = candidates[-1].results["win"]
                        # candidates = [e for e in moves if e.results["win"] == mv]
                        candidates.sort(key=lambda x: x.evaluation)
                        mv = candidates[-1].evaluation
                        candidates = [e for e in moves if e.evaluation == mv]
                else:
                    candidates = [e for e in moves]
                    candidates.sort(key=lambda x: x.evaluation)
                    mv = candidates[-1].evaluation
                    candidates = [e for e in moves if e.evaluation == mv]
                # elif eval == "lose":
                # elif eval == "draw":

        move = randint(0, len(candidates) - 1)
        print(f"child index {move}")

        for i in range(len(candidates[move].board)):
            e = candidates[move].board[i]
            if e != board[i]:
                move = i
                break

        return move
