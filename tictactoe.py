import tkinter as tk
from tkinter import messagebox

# Initialize the main window
root = tk.Tk()
root.title("Tic Tac Toe")

# Game variables
player = "X"
board = [["", "", ""], ["", "", ""], ["", "", ""]]

# Function to check if there's a winner
def check_winner():
    for i in range(3):
        # Check rows and columns
        if board[i][0] == board[i][1] == board[i][2] != "":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != "":
            return board[0][i]
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]
    # Check for tie
    if all(board[i][j] != "" for i in range(3) for j in range(3)):
        return "Tie"
    return None

# Function to reset the game
def reset_game():
    global player, board
    player = "X"
    board = [["", "", ""], ["", "", ""], ["", "", ""]]
    for button in buttons:
        button.config(text="", state="normal")

# Function to handle a button click
def button_click(row, col):
    global player
    if board[row][col] == "":
        board[row][col] = player
        buttons[row * 3 + col].config(text=player, state="disabled")
        winner = check_winner()
        if winner:
            if winner == "Tie":
                messagebox.showinfo("Tic Tac Toe", "It's a tie!")
            else:
                messagebox.showinfo("Tic Tac Toe", f"Player {winner} wins!")
            reset_game()
        else:
            # Switch player
            player = "O" if player == "X" else "X"

# Create 3x3 grid of buttons
buttons = []
for i in range(3):
    for j in range(3):
        button = tk.Button(root, text="", font=("Arial", 24), width=5, height=2,
                           command=lambda row=i, col=j: button_click(row, col))
        button.grid(row=i, column=j)
        buttons.append(button)

# Run the GUI loop
root.mainloop()
