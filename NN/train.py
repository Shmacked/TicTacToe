import sys
import os

# This adds the folder ABOVE 'NN' to the path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import TTT as ttt
import model as m
import torch
from NN.load import load_model
from NN.helpers import plot_loss, plot_games_in_batches
from datetime import datetime
from pathlib import Path
import random


device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def play_game(model, device, random_move_chance=0.5, constrain_weights=True):
    model.eval()
    game = ttt.ttt()
    illegal_moves = []

    if constrain_weights:
        if random_move_chance > 0.5:
            random_move_chance = 0.75
        elif random_move_chance > 0.25:
            random_move_chance = 0.5
        elif random_move_chance > 0.1:
            random_move_chance = 0.25
        elif random_move_chance > 0.05:
            random_move_chance = 0.1
        elif random_move_chance > 0.01:
            random_move_chance = 0.05
        else:
            random_move_chance = 0.01

    with torch.no_grad():
        while not game.gameover():
            board = game.board
            if game.turn == "computer":
                board = game.invert_board(board=board)
            hidden_board = game.to_hidden_board_tensor(board=board)
            board_tensor = hidden_board.float().unsqueeze(0).to(device)
            
            mask = torch.tensor([
                -1e10 if board[i] != 0 else 0 for i in range(9)
            ]).to(device)

            placement_error = True
            moves = model.forward(board_tensor).squeeze(0)
            while placement_error:
                # Inside play_game:
                probs = torch.softmax(moves + mask, dim=0) # Turn scores into %
                # This picks an index based on the percentages
                if random.random() < random_move_chance:
                    available_moves = game.available_slots()
                    model_move = available_moves[random.randint(0, len(available_moves) - 1)]
                else:
                    model_move = torch.multinomial(probs, 1).item()
                # model_move = move.argmax().item() if game.turn == "player1" else move.argmin().item()
                # model_move = model.argmax().item()
                try:
                    game.place_checker(model_move)
                    placement_error = False
                except ttt.PlacementError as e:
                    illegal_moves.append((game.board.copy(), model_move))
    return game, illegal_moves

def generate_batch(model, device, batch_size=32, random_move_chance=0.5, constrain_weights=True):
    games = [play_game(model, device, random_move_chance, constrain_weights) for _ in range(batch_size)]
    return games

def train(model, device, episodes=1000, lr=0.001, batch_size=32, entropy_bonus=0.01, random_move_chance=0.5, constrain_weights=True):
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    start_time = datetime.now()
    games_played = []
    games_won = []
    games_lost = []
    entropy_bonus_loss = entropy_bonus / episodes
    one_percent = int(episodes / 100)
    for episode in range(episodes):
        batch = generate_batch(model, device, batch_size, random_move_chance * episode / episodes, constrain_weights)
        model.train()
        optimizer.zero_grad()
        batch_loss = torch.tensor(0.0).to(device)
        illegal_move_loss = torch.tensor(0.0).to(device)
        games_played_in_batch = 0
        games_won_in_batch = 0
        games_lost_in_batch = 0
        for game, illegal_moves in batch:
            # reward = (( 9 - len(game.game_history)) / 4) * reward if (9 - len(game.game_history)) % 2 == 0 else reward
            # reward = -0.1 if game.winner == "tie" else reward
            # reward = 0.1 if reward == 0 else reward # when the AI wins on the last move

            history = game.history_to_states()

            current_game_loss = torch.tensor(0.0).to(device)
            current_illegal_move_loss = torch.tensor(0.0).to(device)

            for i, state in enumerate(history):
                reward = game.reward()
                if i % 2 == 1:
                    state = game.invert_board(board=state)
                    reward = -reward
                    reward = 1 if reward == 0 else reward
                action = game.game_history[i] - 1
                tensor = game.to_hidden_board_tensor(board=state).unsqueeze(0).to(device)
                outputs = model.forward(tensor)
                mask = torch.tensor([-1e10 if s != 0 else 0 for s in state]).to(device)
                probs = torch.softmax(outputs + mask, dim=1)
                entropy = -torch.sum(probs * torch.log(probs + 1e-9))
                log_prob = torch.log(probs[0][action] + 1e-9)
                current_game_loss += (-log_prob * reward) - (entropy_bonus * entropy)
            
            # for illegal_move_board, move in illegal_moves:
            #     if game.count_turns(board=illegal_move_board) % 2 == 1:
            #         illegal_move_board = game.invert_board(board=illegal_move_board)
            #     tensor = game.to_hidden_board_tensor(board=illegal_move_board).unsqueeze(0).to(device)
            #     outputs = model.forward(tensor)
            #     probs = torch.softmax(outputs, dim=1)

            #     log_prob_illegal = torch.log(probs[0][move] + 1e-9)
            #     # current_loss += (-log_prob_illegal * -2.0)
            #     current_illegal_move_loss += (-log_prob_illegal * 1.0)

            current_loss = current_game_loss + current_illegal_move_loss

            batch_loss += current_loss
            games_played_in_batch += 1
            games_won_in_batch += 1 if game.reward() == 1 else 0
            games_lost_in_batch += 1 if game.reward() == -1 else 0
        
        games_played.append(games_played_in_batch)
        games_won.append(games_won_in_batch)
        games_lost.append(games_lost_in_batch)
        
        (batch_loss / batch_size).backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
        optimizer.step()

        entropy_bonus = max(0, entropy_bonus - entropy_bonus_loss)
        
        if episode % one_percent == 0:
            print(f"episode: {episode}")
            game.display_board()
            print(f"log_prob: {log_prob.item()}")
            print(f"current_game_loss: {current_game_loss.item()}")
            print(f"illegal_move_loss: {current_illegal_move_loss.item()}")
            print(f"current_loss: {current_loss.item()}")
            print(f"batch_loss: {batch_loss.item()}")
            print(f"game_winner: {game.winner}")
            print(f"game_reward: {game.reward()} -> {reward}")
            print()
        
        ten_percent = int(episodes / 10)
        if episode % ten_percent == 0 and episode != 0:
            torch.save(model.state_dict(), f"models/model_{start_time.strftime('%Y%m%d_%H%M%S')}_{episode}.pth")
    return model, games_played, games_won, games_lost

if __name__ == "__main__":
    if Path("models/model.pth").exists():
        model = load_model("models/model.pth").to(device)
    else:
        model = m.TTT_Model().to(device)
    # model, games_played, games_won, games_lost = train(model, device, batch_size=32, episodes=1500, lr=0.0001, random_move_chance=0.5, constrain_weights=True)
    model, games_played, games_won, games_lost = train(model, device, batch_size=32, episodes=500, lr=0.0001, random_move_chance=0, constrain_weights=False)
    _games_played = sum(games_played)
    _games_won = sum(games_won)
    _games_lost = sum(games_lost)
    games_tied = [i - j - k for i, j, k in zip(games_played, games_won, games_lost)]
    _games_tied = sum(games_tied)
    print(f"Games played: {sum(games_played)}")
    print(f"Games won: {_games_won} ({_games_won / _games_played * 100}%)")
    print(f"Games lost: {_games_lost} ({_games_lost / _games_played * 100}%)")
    print(f"Games tied: {_games_tied} ({_games_tied / _games_played * 100}%)")
    plot_games_in_batches(games_won, games_lost, games_tied)
    # model = train(model, device, batch_size=1, episodes=1, lr=0.0001)
    torch.save(model.state_dict(), "models/model.pth")