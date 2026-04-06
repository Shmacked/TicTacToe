import sys
import os

# This adds the folder ABOVE 'NN' to the path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import torch
import model as m
from NN.load import load_model
from NN.train import generate_batch
from NN.helpers import plot_loss, plot_games_in_batches
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def test(model, device, batch_size=32, episodes=10):
    model.eval()
    all_loss = []
    average_all_loss = []
    games_won_in_batches = []
    games_lost_in_batches = []
    games_tied_in_batches = []
    with torch.no_grad():
        for episode in range(episodes):
            batch = generate_batch(model, device, batch_size)
            won = 0
            lost = 0
            tied = 0
            games_loss = 0
            for game, illegal_moves in batch:
                reward = game.reward()
                reward = (( 9 - len(game.game_history)) / 4) * reward if (9 - len(game.game_history)) % 2 == 0 else reward
                reward = -0.1 if game.winner == "tie" else reward
                reward = 0.1 if reward == 0 else reward # when the AI wins on the last move
                history = game.history_to_states()
                for i, state in enumerate(history):
                    if i % 2 == 0:
                        state = game.invert_board(board=state)
                    action = game.game_history[i] - 1
                    tensor = game.to_hidden_board_tensor(board=state).unsqueeze(0).to(device)
                    mask = torch.tensor([-1e10 if s != 0 else 0 for s in state]).to(device)
                    outputs = model.forward(tensor)
                    probs = torch.softmax(outputs + mask, dim=1)
                    entropy = -torch.sum(probs * torch.log(probs + 1e-9))
                    log_prob = torch.log(probs[0][action] + 1e-9)
                    loss = (log_prob * reward) + (0.01 * entropy)
                    games_loss += loss.item()
                won += 1 if game.winner == "player1" else 0
                lost += 1 if game.winner == "computer" else 0
                tied += 1 if game.winner == "tie" else 0
            games_won_in_batches.append(won)
            games_lost_in_batches.append(lost)
            games_tied_in_batches.append(tied)
            all_loss.append(games_loss)
            average_all_loss.append(games_loss / batch_size)
    return all_loss, average_all_loss, games_won_in_batches, games_lost_in_batches, games_tied_in_batches

if __name__ == "__main__":
    model = m.TTT_Model().to(device)
    model = load_model("models/model.pth").to(device)
    # model = load_model("models/model_20260405_143329_900.pth").to(device)
    all_loss, average_all_loss, games_won_in_batches, games_lost_in_batches, games_tied_in_batches = test(model, device, batch_size=16, episodes=25)
    print(f"All loss: {sum(all_loss)}")
    print(f"Average all loss: {sum(average_all_loss) / len(average_all_loss)}")
    print(f"Games won in batches: {sum(games_won_in_batches)}")
    print(f"Games lost in batches: {sum(games_lost_in_batches)}")
    print(f"Games tied in batches: {sum(games_tied_in_batches)}")
    plot_loss(all_loss)
    # plot_loss(average_all_loss) is the same
    plot_games_in_batches(games_won_in_batches, games_lost_in_batches, games_tied_in_batches)