import sys
import os

# This adds the folder ABOVE 'NN' to the path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from TTT import ttt as _ttt
import torch


def test_count_turns():
    ttt = _ttt()
    ttt.change_board([0, 0, 0, 0, 0, 0, 0, 0, 0])
    assert ttt.count_turns() == 0
    ttt.place_checker(0)
    assert ttt.count_turns() == 1
    ttt.place_checker(6)
    assert ttt.count_turns() == 2
    ttt.place_checker(1)
    assert ttt.count_turns() == 3
    ttt.place_checker(7)
    assert ttt.count_turns() == 4
    ttt.place_checker(3)
    assert ttt.count_turns() == 5
    ttt.place_checker(2)
    assert ttt.count_turns() == 6
    ttt.place_checker(8)
    assert ttt.count_turns() == 7
    ttt.place_checker(5)
    assert ttt.count_turns() == 8
    ttt.place_checker(4)
    assert ttt.count_turns() == 9

def test_history_to_states():
    ttt = _ttt()
    ttt.change_board([0, 0, 0, 0, 0, 0, 0, 0, 0])
    print(ttt.history_to_states())
    assert ttt.history_to_states() == []
    ttt.place_checker(0)
    assert ttt.history_to_states() == [[1, 0, 0, 0, 0, 0, 0, 0, 0]]
    ttt.place_checker(6)
    assert ttt.history_to_states() == [[1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 2, 0, 0]]
    ttt.place_checker(1)
    assert ttt.history_to_states() == [[1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 0, 0]]
    ttt.place_checker(7)
    assert ttt.history_to_states() == [[1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 2, 0]]
    ttt.place_checker(3)
    assert ttt.history_to_states() == [[1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 2, 0], [1, 1, 0, 1, 0, 0, 2, 2, 0]]
    ttt.place_checker(2)
    assert ttt.history_to_states() == [[1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 2, 0], [1, 1, 0, 1, 0, 0, 2, 2, 0], [1, 1, 2, 1, 0, 0, 2, 2, 0]]
    ttt.place_checker(8)
    assert ttt.history_to_states() == [[1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 2, 0], [1, 1, 0, 1, 0, 0, 2, 2, 0], [1, 1, 2, 1, 0, 0, 2, 2, 0], [1, 1, 2, 1, 0, 0, 2, 2, 1]]
    ttt.place_checker(5)
    assert ttt.history_to_states() == [[1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 2, 0], [1, 1, 0, 1, 0, 0, 2, 2, 0], [1, 1, 2, 1, 0, 0, 2, 2, 0], [1, 1, 2, 1, 0, 0, 2, 2, 1], [1, 1, 2, 1, 0, 2, 2, 2, 1]]
    ttt.place_checker(4)
    assert ttt.history_to_states() == [[1, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 0, 0], [1, 1, 0, 0, 0, 0, 2, 2, 0], [1, 1, 0, 1, 0, 0, 2, 2, 0], [1, 1, 2, 1, 0, 0, 2, 2, 0], [1, 1, 2, 1, 0, 0, 2, 2, 1], [1, 1, 2, 1, 0, 2, 2, 2, 1], [1, 1, 2, 1, 1, 2, 2, 2, 1]]
    
def test_invert_board():
    ttt = _ttt()
    assert ttt.invert_board(board=[1, 0, 0, 0, 0, 0, 0, 0, 0]) == [2, 0, 0, 0, 0, 0, 0, 0, 0]
    assert ttt.invert_board(board=[2, 0, 0, 0, 0, 0, 0, 0, 0]) == [1, 0, 0, 0, 0, 0, 0, 0, 0]
    assert ttt.invert_board(board=[1, 2, 0, 0, 0, 0, 0, 0, 0]) == [2, 1, 0, 0, 0, 0, 0, 0, 0]
    assert ttt.invert_board(board=[2, 1, 0, 0, 0, 0, 0, 0, 0]) == [1, 2, 0, 0, 0, 0, 0, 0, 0]
    assert ttt.invert_board(board=[1, 2, 1, 0, 0, 0, 0, 0, 0]) == [2, 1, 2, 0, 0, 0, 0, 0, 0]
    assert ttt.invert_board(board=[2, 1, 2, 0, 0, 0, 0, 0, 0]) == [1, 2, 1, 0, 0, 0, 0, 0, 0]
    assert ttt.invert_board(board=[1, 2, 1, 2, 0, 0, 0, 0, 0]) == [2, 1, 2, 1, 0, 0, 0, 0, 0]
    assert ttt.invert_board(board=[2, 1, 2, 1, 0, 0, 0, 0, 0]) == [1, 2, 1, 2, 0, 0, 0, 0, 0]
    assert ttt.invert_board(board=[1, 2, 1, 2, 1, 0, 0, 0, 0]) == [2, 1, 2, 1, 2, 0, 0, 0, 0]
    assert ttt.invert_board(board=[2, 1, 2, 1, 2, 0, 0, 0, 0]) == [1, 2, 1, 2, 1, 0, 0, 0, 0]
    assert ttt.invert_board(board=[1, 2, 1, 2, 1, 2, 0, 0, 0]) == [2, 1, 2, 1, 2, 1, 0, 0, 0]
    assert ttt.invert_board(board=[2, 1, 2, 1, 2, 1, 0, 0, 0]) == [1, 2, 1, 2, 1, 2, 0, 0, 0]
    assert ttt.invert_board(board=[1, 2, 1, 2, 1, 2, 1, 0, 0]) == [2, 1, 2, 1, 2, 1, 2, 0, 0]
    assert ttt.invert_board(board=[2, 1, 2, 1, 2, 1, 2, 0, 0]) == [1, 2, 1, 2, 1, 2, 1, 0, 0]
    assert ttt.invert_board(board=[1, 2, 1, 2, 1, 2, 1, 2, 0]) == [2, 1, 2, 1, 2, 1, 2, 1, 0]
    assert ttt.invert_board(board=[2, 1, 2, 1, 2, 1, 2, 1, 0]) == [1, 2, 1, 2, 1, 2, 1, 2, 0]
    assert ttt.invert_board(board=[1, 2, 1, 2, 1, 2, 1, 2, 1]) == [2, 1, 2, 1, 2, 1, 2, 1, 2]
    assert ttt.invert_board(board=[2, 1, 2, 1, 2, 1, 2, 1, 2]) == [1, 2, 1, 2, 1, 2, 1, 2, 1]

def test_reward():
    ttt = _ttt()
    ttt.change_board([1, 1, 1, 0, 0, 0, 0, 0, 0])
    ttt.winner = "player1"
    assert ttt.reward() == 1
    ttt.change_board([0, 0, 0, 1, 1, 1, 0, 0, 0])
    ttt.winner = "player1"
    assert ttt.reward() == 1
    ttt.change_board([0, 0, 0, 0, 0, 0, 1, 1, 1])
    ttt.winner = "player1"
    assert ttt.reward() == 1
    ttt.change_board([1, 0, 0, 1, 0, 0, 1, 0, 0])
    ttt.winner = "player1"
    assert ttt.reward() == 1
    ttt.change_board([0, 1, 0, 0, 1, 0, 0, 1, 0])
    ttt.winner = "player1"
    assert ttt.reward() == 1
    ttt.change_board([0, 0, 1, 0, 0, 1, 0, 0, 1])
    ttt.winner = "player1"
    assert ttt.reward() == 1
    ttt.change_board([2, 2, 2, 0, 0, 0, 0, 0, 0])
    ttt.winner = "computer"
    assert ttt.reward() == -1
    ttt.change_board([1, 1, 2, 1, 1, 2, 2, 2, 1])
    ttt.winner = "tie"
    assert ttt.reward() == 0

def test_normalize_board():
    ttt = _ttt()
    assert ttt.normalize_board(board=[0, 0, 0, 0, 0, 0, 0, 0, 0]) == [0, 0, 0, 0, 0, 0, 0, 0, 0]
    assert ttt.normalize_board(board=[1, 1, 2, 1, 1, 2, 2, 2, 1]) == [1, 1, -1, 1, 1, -1, -1, -1, 1]
    assert ttt.normalize_board(board=[1, 1, 2, 0, 1, 2, 2, 2, 1]) == [1, 1, -1, 0, 1, -1, -1, -1, 1]

def test_denormalize_board():
    ttt = _ttt()
    assert ttt.denormalize_board(board=[0, 0, 0, 0, 0, 0, 0, 0, 0]) == [0, 0, 0, 0, 0, 0, 0, 0, 0]
    assert ttt.denormalize_board(board=[1, 1, -1, 1, 1, -1, -1, -1, 1]) == [1, 1, 2, 1, 1, 2, 2, 2, 1]
    assert ttt.denormalize_board(board=[1, 1, -1, 0, 1, -1, -1, -1, 1]) == [1, 1, 2, 0, 1, 2, 2, 2, 1]

def test_to_hidden_board():
    ttt = _ttt()
    assert ttt.to_hidden_board(board=[0, 0, 0, 0, 0, 0, 0, 0, 0]) == [1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0]
    assert ttt.to_hidden_board(board=[1, 1, 2, 1, 1, 2, 2, 2, 1]) == [0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0]
    assert ttt.to_hidden_board(board=[1, 1, 2, 0, 1, 2, 2, 2, 1]) == [0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0]

def test_count_zeros():
    ttt = _ttt()
    assert ttt.count_zeros(board=[0, 0, 0, 0, 0, 0, 0, 0, 0]) == 9
    assert ttt.count_zeros(board=[1, 0, 0, 0, 0, 0, 0, 0, 0]) == 8
    assert ttt.count_zeros(board=[1, 0, 2, 0, 0, 0, 0, 0, 0]) == 7
    assert ttt.count_zeros(board=[1, 1, 2, 0, 0, 0, 0, 0, 0]) == 6
    assert ttt.count_zeros(board=[1, 1, 2, 0, 0, 2, 0, 0, 0]) == 5
    assert ttt.count_zeros(board=[1, 1, 2, 1, 0, 2, 0, 0, 0]) == 4
    assert ttt.count_zeros(board=[1, 1, 2, 1, 0, 2, 2, 0, 0]) == 3
    assert ttt.count_zeros(board=[1, 1, 2, 1, 1, 2, 2, 0, 0]) == 2
    assert ttt.count_zeros(board=[1, 1, 2, 1, 1, 2, 2, 2, 0]) == 1
    assert ttt.count_zeros(board=[1, 1, 2, 1, 1, 2, 2, 2, 1]) == 0

def test_rotate_board():
    ttt = _ttt()
    board = [1, 1, 2, 1, 1, 2, 2, 2, 1]
    assert ttt.rotate_board(board=board) == [2, 1, 1, 2, 1, 1, 1, 2, 2]