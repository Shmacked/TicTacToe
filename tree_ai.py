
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
        self.results = dict({"player1": 0, "player2": 0, "tie": 0, "best_children": [], "win": 0, "lose": 0, "mov": 0})
        #self.results = dict({"player1": 0, "player2": 0, "tie": 0, "eval": 0})


class ai_tree:
    def __init__(self):
        self.game = ttt(player1="player1", player2="player2", ai_type=None, GoM=False)
        self.root = ai_tree_node(board=self.game.board)
        self.construct(self.root)

    def construct(self, currNode):
        i = 0
        available_slots = self.game.available_slots()
        currBoard = list(currNode.board)

        while i < len(available_slots):
            #create the child
            currNode.children.append(ai_tree_node(parent=currNode))
            #place a checker in the first available spot on the current board
            self.game.place_checker(available_slots[i])
            #update the child's board to reflect the checker placement
            currNode.children[i].board = list(self.game.board)
            #if placing the checker ended the game
            if self.game.gameover() is True:
                currNode.children[i].results[self.game.winner] += 1
                currNode.children[i].totals["win-c"] = 0 if self.game.winner == self.game.turn else 1
                currNode.children[i].totals["loss-c"] = 0 if self.game.winner == self.game.next_turn else 1
                currNode.children[i].totals["draw-c"] = 1 if self.game.winner == "tie" else 0
                w, l, t = (currNode.children[i].totals["win-c"], currNode.children[i].totals["loss-c"], currNode.children[i].totals["draw-c"])
                # if currNode.children[i].totals["win-c"] > 0:
                #     currNode.children[i].status = "win"
                # elif currNode.children[i].totals["loss-c"] > 0:
                #     currNode.children[i].status = "loss-c"
                # else:
                #     currNode.children[i].status = "tie"
                if w > l and w > t:
                    currNode.children[i].status = "win"
                elif l > w and l > t:
                    currNode.children[i].status = "lose"
                elif t > w and t > l:
                    currNode.children[i].status = "tie"
                else:
                    currNode.children[i].status = "unclear"
                currNode.children[i].evaluation = currNode.children[i].results[self.game.turn] +\
                                                  currNode.children[i].results["tie"] +\
                                                  (-1 * currNode.children[i].results[self.game.next_turn])
            else:
                self.construct(currNode.children[i])
            currNode.children[i].move = available_slots[i]

            currNode.results["player1"] += currNode.children[i].results["player1"]
            currNode.results["player2"] += currNode.children[i].results["player2"]
            currNode.results["tie"] += currNode.children[i].results["tie"]
            #currNode.results["win"] = currNode.results[self.game.turn] / (currNode.results["player1"] + currNode.results["player2"] + currNode.results["tie"])
            #currNode.results["lose"] = currNode.results["player1" if self.game.turn == "player2" else "player2"] / (currNode.results["player1"] + currNode.results["player2"] + currNode.results["tie"])
            self.game.change_board(currBoard)
            p1 = (-1 * currNode.results["player1"]) if self.game.turn == "player1" else currNode.results["player1"]
            p2 = (-1 * currNode.results["player2"]) if self.game.turn == "player2" else currNode.results["player2"]
            tie = currNode.results["tie"]
            currNode.evaluation = p1 + p2 + tie
            i += 1

        # for some reason loss-c isn't being counted properly...
        candidates = list(currNode.children)
        search_order = list([self.game.turn, self.game.next_turn, "tie"])
        for search in search_order:
            searched = []
            i = biggest = 0
            while i < len(candidates):
                j = count = 0
                if candidates[i].results[search] not in searched:
                    while j < len(candidates):
                        if candidates[j].results[search] == candidates[i].results[search] and candidates[i].results[search] > 0:
                            count += 1
                        j += 1
                    if count > biggest:
                        biggest = count
                    searched.append(candidates[i].results[search])
                i += 1
            if search == search_order[0]:
                currNode.totals["win-c"] = biggest
            elif search == search_order[1]:
                currNode.totals["loss-c"] = biggest
            else:
                currNode.totals["draw-c"] = biggest

        s = ["win-c", "loss-c", "draw-c"]
        t = currNode.totals
        biggest = 0
        status = ""
        # if win-c, loss-c, and draw-c are all equal, play for a win!
        if t[s[0]] == t[s[1]] and t[s[1]] == t[s[2]]:
            status = "win-c"
        elif t[s[0]] < t[s[1]] and t[s[1]] >= t[s[2]]:
            status = "win-c"
            #status = "draw-c"
        elif t[s[0]] == t[s[1]] and t[s[2]] > t[s[0]]:
            status = "draw-c"
        else:
            for each in s:
                if t[each] > biggest:
                    status = each
                #if status == "draw-c":
                    #status = "win-c"

        currNode.status = status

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

        for k in [[e.evaluation, e.totals, e.results, i, len(e.children), len(moves)] for i, e in enumerate(moves)]:
            total = k[2]["player1"] + k[2]["player2"] + k[2]["tie"]
            k[2]["win"] = round(k[2][turn] / total, 3)
            k[2]["lose"] = round(k[2]["player1" if turn == "player2" else "player2"] / total, 3)
            k[2]["dif"] = round(abs(k[2]["win"] - k[2]["lose"]), 3)
            k[2]["sum"] = round(abs(k[2]["win"] + k[2]["lose"]), 3)
            k[2]["net"] = round(abs(k[2]["sum"] - k[2]["dif"]), 3)
            k[2]["mov"] = (round(k[2][turn] / k[4] if k[4] > 0 else 1), round(k[2][turn] / k[5] if k[5] > 0 else 1))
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
        mvalm = [e.results["mov"] for e in moves]
        mvall.sort()
        mvalw.sort()
        mvald.sort()
        mvals.sort()
        mvaln.sort()
        mvalm.sort()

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
