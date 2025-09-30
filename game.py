import numpy as np
import random
from typing import List, Tuple, Optional
import tkinter as tk
from tkinter import messagebox, ttk
import os

class ConnectFour:
    def __init__(self, rows=6, cols=7):
        self.rows = rows
        self.cols = cols
        self.board = np.zeros((rows, cols), dtype=int)
        self.current_player = 1  # Player 1 starts
        self.game_over = False
        self.winner = None

    def reset(self):
        """Reset the game to initial state"""
        self.board = np.zeros((self.rows, self.cols), dtype=int)
        self.current_player = 1
        self.game_over = False
        self.winner = None

    def drop_disc(self, col: int) -> bool:
        """Drop a disc in the specified column"""
        if self.game_over or col < 0 or col >= self.cols:
            return False

        # Find the first empty row in the column
        for row in range(self.rows-1, -1, -1):
            if self.board[row][col] == 0:
                self.board[row][col] = self.current_player

                # Check for win
                if self.check_win(row, col):
                    self.game_over = True
                    self.winner = self.current_player
                # Check for draw
                elif np.all(self.board != 0):
                    self.game_over = True
                else:
                    # Switch player
                    self.current_player = 3 - self.current_player  # Switches between 1 and 2

                return True
        return False  # Column is full

    def check_win(self, row: int, col: int) -> bool:
        """Check if the last move resulted in a win"""
        player = self.board[row][col]

        # Check horizontal
        for c in range(max(0, col-3), min(self.cols-3, col+1)):
            if all(self.board[row][c+i] == player for i in range(4)):
                return True

        # Check vertical
        for r in range(max(0, row-3), min(self.rows-3, row+1)):
            if all(self.board[r+i][col] == player for i in range(4)):
                return True

        # Check diagonal (top-left to bottom-right)
        for i in range(-3, 1):
            r, c = row + i, col + i
            if r >= 0 and c >= 0 and r+3 < self.rows and c+3 < self.cols:
                if all(self.board[r+j][c+j] == player for j in range(4)):
                    return True

        # Check diagonal (top-right to bottom-left)
        for i in range(-3, 1):
            r, c = row + i, col - i
            if r >= 0 and c-3 >= 0 and r+3 < self.rows and c < self.cols:
                if all(self.board[r+j][c-j] == player for j in range(4)):
                    return True

        return False

    def get_valid_moves(self) -> List[int]:
        """Get list of columns that are not full"""
        return [col for col in range(self.cols) if self.board[0][col] == 0]

    def is_valid_move(self, col: int) -> bool:
        """Check if a move is valid"""
        return col in self.get_valid_moves()

class ConnectFourGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Connect Four - GUI Edition")
        self.root.configure(bg="#f0f0f0")
        self.root.resizable(False, False)

        # Center the window
        window_width = 500
        window_height = 600
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")

        self.game = ConnectFour()
        self.cell_size = 50
        self.canvas_width = self.game.cols * self.cell_size
        self.canvas_height = self.game.rows * self.cell_size

        # Title
        self.title_label = tk.Label(root, text="Connect Four", font=("Arial", 24, "bold"), bg="#f0f0f0", fg="#333")
        self.title_label.pack(pady=10)

        # Top frame for controls
        self.control_frame = tk.Frame(root, bg="#f0f0f0")
        self.control_frame.pack(pady=5)

        self.status_label = tk.Label(self.control_frame, text="Your turn (Red)", font=("Arial", 12), bg="#f0f0f0", fg="#333")
        self.status_label.pack(side=tk.TOP, pady=5)

        self.agent_var = tk.StringVar(value="random")
        self.agent_label = tk.Label(self.control_frame, text="AI Opponent:", font=("Arial", 10), bg="#f0f0f0")
        self.agent_label.pack(side=tk.LEFT, padx=5)
        self.agent_combo = ttk.Combobox(self.control_frame, textvariable=self.agent_var,
                                        values=["random", "rule-based", "minimax", "rl"], state="readonly", width=10)
        self.agent_combo.pack(side=tk.LEFT, padx=5)
        self.agent_combo.bind("<<ComboboxSelected>>", self.change_agent)

        self.reset_button = tk.Button(self.control_frame, text="New Game", command=self.reset_game, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        self.reset_button.pack(side=tk.LEFT, padx=10)

        # Canvas for board with border
        self.canvas_frame = tk.Frame(root, bg="#f0f0f0")
        self.canvas_frame.pack(pady=10)
        self.canvas = tk.Canvas(self.canvas_frame, width=self.canvas_width, height=self.canvas_height, bg="#0066cc", relief="sunken", bd=2)
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.handle_click)

        self.agent = RandomAgent(2)
        self.draw_board()

    def draw_board(self):
        self.canvas.delete("all")
        for r in range(self.game.rows):
            for c in range(self.game.cols):
                x1 = c * self.cell_size
                y1 = r * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                self.canvas.create_rectangle(x1, y1, x2, y2, fill="blue", outline="black")
                piece = self.game.board[r][c]
                if piece == 0:
                    color = "white"
                elif piece == 1:
                    color = "red"
                else:
                    color = "yellow"
                self.canvas.create_oval(x1+5, y1+5, x2-5, y2-5, fill=color)

        # Update status
        if self.game.game_over:
            if self.game.winner:
                winner_text = "Red (You) wins!" if self.game.winner == 1 else f"{self.agent_var.get().title()} AI wins!"
            else:
                winner_text = "It's a draw!"
            self.status_label.config(text=winner_text)
        else:
            player_text = "Your turn (Red)" if self.game.current_player == 1 else f"{self.agent_var.get().title()} AI's turn (Yellow)"
            self.status_label.config(text=player_text)

    def handle_click(self, event):
        if self.game.game_over or self.game.current_player != 1:
            return
        col = event.x // self.cell_size
        if col in self.game.get_valid_moves():
            self.make_move(col)

    def make_move(self, col):
        if self.game.drop_disc(col):
            self.draw_board()
            if self.game.game_over:
                self.show_winner()
                return
            if self.game.current_player == 2:
                self.root.after(500, self.agent_move)

    def agent_move(self):
        if self.game.game_over or self.game.current_player != 2:
            return
        col = self.agent.get_move(self.game)
        self.make_move(col)

    def show_winner(self):
        if self.game.winner:
            winner = "You (Red)" if self.game.winner == 1 else f"{self.agent_var.get().title()} AI (Yellow)"
            messagebox.showinfo("Game Over", f"{winner} wins!")
        else:
            messagebox.showinfo("Game Over", "It's a draw!")

    def change_agent(self, event=None):
        agent_type = self.agent_var.get()
        if agent_type == "random":
            self.agent = RandomAgent(2)
        elif agent_type == "rule-based":
            self.agent = RuleBasedAgent(2)
        elif agent_type == "minimax":
            self.agent = MinimaxAgent(2, depth=4)
        elif agent_type == "rl":
            if os.path.exists("agent2_model.pth"):
                self.agent = RLAgent(2, training=False)
                try:
                    self.agent.load_model("agent2_model.pth")
                except:
                    messagebox.showwarning("Warning", "Could not load RL model. Using random agent.")
                    self.agent = RandomAgent(2)
            else:
                messagebox.showwarning("Warning", "No RL model found. Please run 'python train.py' in the terminal to train the model first, then restart the game.")
                self.agent_var.set("random")
                self.agent = RandomAgent(2)

    def reset_game(self):
        self.game.reset()
        self.draw_board()

# Agent classes (RandomAgent, RuleBasedAgent, MinimaxAgent, RLAgent) should be included here or imported

class RandomAgent:
    def __init__(self, player_number: int):
        self.player_number = player_number

    def get_move(self, game: ConnectFour) -> int:
        valid_moves = game.get_valid_moves()
        return random.choice(valid_moves) if valid_moves else -1

class RuleBasedAgent:
    """An agent that uses strategic rules to make smart moves"""

    def __init__(self, player_number: int):
        self.player_number = player_number
        self.opponent_number = 3 - player_number

    def get_move(self, game: ConnectFour) -> int:
        """Choose the best move based on strategic rules"""
        valid_moves = game.get_valid_moves()
        if not valid_moves:
            return -1

        # Rule 1: Win immediately if possible
        winning_move = self.find_winning_move(game, self.player_number)
        if winning_move is not None:
            return winning_move

        # Rule 2: Block opponent's immediate win
        blocking_move = self.find_winning_move(game, self.opponent_number)
        if blocking_move is not None:
            return blocking_move

        # Rule 3: Create future winning opportunities
        strategic_move = self.find_strategic_move(game)
        if strategic_move is not None:
            return strategic_move

        # Rule 4: Prefer center columns
        return self.prefer_center(valid_moves, game.cols)

    def find_winning_move(self, game: ConnectFour, player: int) -> Optional[int]:
        """Find a move that wins the game immediately"""
        for col in game.get_valid_moves():
            # Test this move
            row = self.get_next_open_row(game, col)
            if row is None:
                continue

            # Check if this move wins
            if self.would_win(game, row, col, player):
                return col
        return None

    def find_strategic_move(self, game: ConnectFour) -> Optional[int]:
        """Find moves that create good future positions"""
        valid_moves = game.get_valid_moves()
        best_score = -1000
        best_move = None

        for col in valid_moves:
            score = self.evaluate_move(game, col, self.player_number)
            if score > best_score:
                best_score = score
                best_move = col

        return best_move if best_score > -1000 else None

    def evaluate_move(self, game: ConnectFour, col: int, player: int) -> int:
        """Evaluate how good a move is"""
        score = 0
        row = self.get_next_open_row(game, col)
        if row is None:
            return -1000

        # Score based on potential to create connections
        score += self.evaluate_direction(game, row, col, player, 0, 1)   # Horizontal
        score += self.evaluate_direction(game, row, col, player, 1, 0)   # Vertical
        score += self.evaluate_direction(game, row, col, player, 1, 1)   # Diagonal /
        score += self.evaluate_direction(game, row, col, player, 1, -1)  # Diagonal \

        # Prefer center columns
        center = game.cols // 2
        score += max(0, 3 - abs(col - center))

        return score

    def evaluate_direction(self, game: ConnectFour, row: int, col: int,
                          player: int, row_dir: int, col_dir: int) -> int:
        """Evaluate potential in one direction"""
        score = 0
        consecutive = 0
        empty_spaces = 0

        # Check both directions
        for direction in [-1, 1]:
            for step in range(1, 4):
                r = row + step * row_dir * direction
                c = col + step * col_dir * direction

                if not (0 <= r < game.rows and 0 <= c < game.cols):
                    break

                if game.board[r][c] == player:
                    consecutive += 1
                elif game.board[r][c] == 0:
                    if r == game.rows - 1 or game.board[r+1][c] != 0:  # Playable space
                        empty_spaces += 1
                    break
                else:  # Opponent's piece
                    break

        # Score based on consecutive pieces and empty spaces
        if consecutive >= 1:
            score += consecutive * 10 + empty_spaces * 5

        return score

    def would_win(self, game: ConnectFour, row: int, col: int, player: int) -> bool:
        """Check if placing a piece at (row, col) would win the game"""
        # Simulate the move
        original_value = game.board[row][col]
        game.board[row][col] = player

        # Check for win
        would_win = game.check_win(row, col)

        # Restore original value
        game.board[row][col] = original_value

        return would_win

    def get_next_open_row(self, game: ConnectFour, col: int) -> Optional[int]:
        """Find the next open row in a column"""
        for row in range(game.rows-1, -1, -1):
            if game.board[row][col] == 0:
                return row
        return None

    def prefer_center(self, valid_moves: List[int], num_cols: int) -> int:
        """Prefer moves closer to the center"""
        center = num_cols // 2
        return min(valid_moves, key=lambda x: abs(x - center))

class MinimaxAgent:
    """An agent that uses the Minimax algorithm with alpha-beta pruning"""

    def __init__(self, player_number: int, depth=4):
        self.player_number = player_number
        self.opponent_number = 3 - player_number
        self.depth = depth

    def get_move(self, game: ConnectFour) -> int:
        """Find the best move using Minimax"""
        valid_moves = game.get_valid_moves()
        best_score = float('-inf')
        best_move = valid_moves[0]

        for col in valid_moves:
            # Make the move
            row = self.get_next_open_row(game, col)
            if row is None:
                continue

            game.board[row][col] = self.player_number
            current_player = game.current_player
            game.current_player = self.opponent_number

            # Evaluate the move
            score = self.minimax(game, self.depth - 1, float('-inf'), float('inf'), False)

            # Undo the move
            game.board[row][col] = 0
            game.current_player = current_player

            if score > best_score:
                best_score = score
                best_move = col

        return best_move

    def minimax(self, game: ConnectFour, depth: int, alpha: float, beta: float, maximizing: bool) -> float:
        """Minimax algorithm with alpha-beta pruning"""
        # Check for terminal states
        if depth == 0 or game.game_over:
            return self.evaluate_board(game)

        valid_moves = game.get_valid_moves()

        if maximizing:
            max_eval = float('-inf')
            for col in valid_moves:
                row = self.get_next_open_row(game, col)
                if row is None:
                    continue

                # Make move
                game.board[row][col] = self.player_number
                current_player = game.current_player
                game.current_player = self.opponent_number

                eval_score = self.minimax(game, depth - 1, alpha, beta, False)

                # Undo move
                game.board[row][col] = 0
                game.current_player = current_player

                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break
            return max_eval
        else:
            min_eval = float('inf')
            for col in valid_moves:
                row = self.get_next_open_row(game, col)
                if row is None:
                    continue

                # Make move
                game.board[row][col] = self.opponent_number
                current_player = game.current_player
                game.current_player = self.player_number

                eval_score = self.minimax(game, depth - 1, alpha, beta, True)

                # Undo move
                game.board[row][col] = 0
                game.current_player = current_player

                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
            return min_eval

    def evaluate_board(self, game: ConnectFour) -> float:
        """Evaluate the board position"""
        if game.winner == self.player_number:
            return 1000
        elif game.winner == self.opponent_number:
            return -1000

        score = 0

        # Evaluate all possible 4-in-a-row windows
        for r in range(game.rows):
            for c in range(game.cols - 3):
                score += self.evaluate_window(game, [(r, c+i) for i in range(4)])

        for r in range(game.rows - 3):
            for c in range(game.cols):
                score += self.evaluate_window(game, [(r+i, c) for i in range(4)])

        for r in range(game.rows - 3):
            for c in range(game.cols - 3):
                score += self.evaluate_window(game, [(r+i, c+i) for i in range(4)])

        for r in range(3, game.rows):
            for c in range(game.cols - 3):
                score += self.evaluate_window(game, [(r-i, c+i) for i in range(4)])

        return score

    def evaluate_window(self, game: ConnectFour, window: List[Tuple[int, int]]) -> int:
        """Evaluate a 4-cell window"""
        player_count = 0
        opponent_count = 0
        empty_count = 0

        for row, col in window:
            if game.board[row][col] == self.player_number:
                player_count += 1
            elif game.board[row][col] == self.opponent_number:
                opponent_count += 1
            else:
                empty_count += 1

        score = 0

        if player_count == 4:
            score += 100
        elif player_count == 3 and empty_count == 1:
            score += 5
        elif player_count == 2 and empty_count == 2:
            score += 2

        if opponent_count == 3 and empty_count == 1:
            score -= 4

        return score

    def get_next_open_row(self, game: ConnectFour, col: int) -> Optional[int]:
        """Find the next open row in a column"""
        for row in range(game.rows-1, -1, -1):
            if game.board[row][col] == 0:
                return row
        return None

import torch
import torch.nn as nn
import torch.optim as optim
from collections import deque

class ConnectFourNN(nn.Module):
    """Neural network for Connect Four Q-learning"""

    def __init__(self, input_size=42, hidden_size=128, output_size=7):
        super(ConnectFourNN, self).__init__()
        self.network = nn.Sequential(
            nn.Linear(input_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, output_size)
        )

    def forward(self, x):
        return self.network(x)

class RLAgent:
    """Reinforcement Learning agent using Deep Q-Learning"""

    def __init__(self, player_number: int, training=True):
        self.player_number = player_number
        self.opponent_number = 3 - player_number
        self.training = training

        # Neural network
        self.model = ConnectFourNN()
        self.target_model = ConnectFourNN()
        self.optimizer = optim.Adam(self.model.parameters(), lr=0.001)

        # Experience replay
        self.memory = deque(maxlen=10000)
        self.batch_size = 32

        # Q-learning parameters
        self.gamma = 0.95  # Discount factor
        self.epsilon = 1.0 if training else 0.0  # Exploration rate
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.995

        # Update target network
        self.update_target_network()

    def get_move(self, game: ConnectFour) -> int:
        """Choose a move using epsilon-greedy policy"""
        valid_moves = game.get_valid_moves()

        if not valid_moves:
            return -1

        # Exploration: random move
        if self.training and random.random() <= self.epsilon:
            return random.choice(valid_moves)

        # Exploitation: best move according to Q-network
        state = self.board_to_tensor(game.board, self.player_number)
        with torch.no_grad():
            q_values = self.model(state)

        # Filter valid moves only
        valid_q_values = {move: q_values[0, move].item() for move in valid_moves}
        best_move = max(valid_q_values, key=valid_q_values.get)

        return best_move

    def remember(self, state, action, reward, next_state, done):
        """Store experience in memory"""
        self.memory.append((state, action, reward, next_state, done))

    def replay(self):
        """Train the network on past experiences"""
        if len(self.memory) < self.batch_size:
            return

        batch = random.sample(self.memory, self.batch_size)
        states = torch.cat([exp[0] for exp in batch])
        actions = torch.tensor([exp[1] for exp in batch])
        rewards = torch.tensor([exp[2] for exp in batch])
        next_states = torch.cat([exp[3] for exp in batch])
        dones = torch.tensor([exp[4] for exp in batch])

        # Current Q values
        current_q_values = self.model(states).gather(1, actions.unsqueeze(1))

        # Next Q values from target network
        with torch.no_grad():
            next_q_values = self.target_model(next_states).max(1)[0]
            target_q_values = rewards + (self.gamma * next_q_values * ~dones)

        # Compute loss
        loss = nn.MSELoss()(current_q_values.squeeze(), target_q_values)

        # Optimize
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

        # Decay epsilon
        if self.epsilon > self.epsilon_min:
            self.epsilon *= self.epsilon_decay

    def update_target_network(self):
        """Update target network with current weights"""
        self.target_model.load_state_dict(self.model.state_dict())

    def board_to_tensor(self, board, perspective_player):
        """Convert board to tensor from perspective of current player"""
        # Flatten board and encode from perspective
        board_flat = board.flatten()
        tensor = torch.zeros(42, dtype=torch.float32)

        for i, cell in enumerate(board_flat):
            if cell == perspective_player:
                tensor[i] = 1.0
            elif cell == 0:
                tensor[i] = 0.0
            else:  # Opponent
                tensor[i] = -1.0

        return tensor.unsqueeze(0)  # Add batch dimension

    def get_next_open_row(self, game: ConnectFour, col: int) -> Optional[int]:
        """Find the next open row in a column"""
        for row in range(game.rows-1, -1, -1):
            if game.board[row][col] == 0:
                return row
        return None

    def save_model(self, path: str):
        """Save the model to a file"""
        torch.save(self.model.state_dict(), path)

    def load_model(self, path: str):
        """Load the model from a file"""
        self.model.load_state_dict(torch.load(path))
        self.target_model.load_state_dict(torch.load(path))

def main():
    root = tk.Tk()
    app = ConnectFourGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
