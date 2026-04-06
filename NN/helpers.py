import matplotlib.pyplot as plt

def plot_loss(all_loss):
    plt.figure(figsize=(10, 5))
    plt.plot(all_loss, label='Loss')
    plt.legend()
    plt.xlabel("Batch (Episode)")
    plt.ylabel("Loss")
    plt.title("Loss per Training Batch")
    plt.grid(True)
    plt.show()

def plot_games_in_batches(games_won_in_batches, games_lost_in_batches, games_tied_in_batches):
    plt.figure(figsize=(10, 5))
    plt.plot(games_won_in_batches, label="Player 1 Wins", color="green")
    plt.plot(games_lost_in_batches, label="Computer Wins", color="red")
    plt.plot(games_tied_in_batches, label="Ties", color="blue")
    
    plt.xlabel("Batch (Episode)")
    plt.ylabel("Number of Games")
    plt.title("Game Outcomes per Training Batch")
    plt.legend()
    plt.grid(True)
    plt.show()