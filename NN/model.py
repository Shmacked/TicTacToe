from torch import nn

import torch

class TTT_Model(nn.Module):
    def __init__(self):
        super(TTT_Model, self).__init__()
        self.sequential = nn.Sequential(
            nn.Linear(27, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, 9)
        )
    
    def forward(self, x):
        return self.sequential(x)
    
    def best_move(self, game, board=None):
        if board is None:
            board = game.board
        if len(game.game_history) % 2 == 1:
            board = game.invert_board(board=board)
        board_tensor = game.to_hidden_board_tensor(board=board)
        board_tensor = board_tensor.float().unsqueeze(0)
        self.eval()
        with torch.no_grad():
            move = self.forward(board_tensor).squeeze(0)
            mask = torch.tensor([-1e10 if s != 0 else 0 for s in board]).float()
            move = move + mask
        player = len(game.game_history) + 1 % 2
        print(move)
        print(f"Best move: {move.argmax().item()} -> Worst move: {move.argmin().item()}")
        return move.argmax().item()