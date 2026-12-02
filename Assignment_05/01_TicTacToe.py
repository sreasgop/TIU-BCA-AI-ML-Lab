# Question: 
# 1. Tic-Tac-Toe Problem using minimax algorithm in Python.



# Code:
import random


class TicTacToe:
    def __init__(self, mistake_chance=0.4):
        self.board = [''] * 9
        self.mistake_chance = mistake_chance

    def display(self):
        print()
        for i in range(0, 9, 3):
            row = [cell if cell != '' else ' ' for cell in self.board[i:i + 3]]
            print(row[0], "|", row[1], "|", row[2])
            if i < 6:
                print("---------")
        print()

    def check_winner(self, player):
        wins = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]

        for line in wins:
            if all(self.board[i] == player for i in line):
                return True
        return False

    def minimax(self, is_max):
        if self.check_winner("X"):
            return 1
        if self.check_winner("O"):
            return -1
        if '' not in self.board:
            return 0

        if is_max:
            best = -100
            for i in range(9):
                if self.board[i] == '':
                    self.board[i] = 'X'
                    score = self.minimax(False)
                    self.board[i] = ''
                    best = max(best, score)
            return best
        else:
            best = 100
            for i in range(9):
                if self.board[i] == '':
                    self.board[i] = 'O'
                    score = self.minimax(True)
                    self.board[i] = ''
                    best = min(best, score)
            return best

    def best_move(self):
        best_score = -100
        move = -1

        for i in range(9):
            if self.board[i] == '':
                self.board[i] = 'X'
                score = self.minimax(False)
                self.board[i] = ''

                if score > best_score:
                    best_score = score
                    move = i
        return move

    def computer_move(self):
        open_spots = [i for i in range(9) if self.board[i] == '']
        if random.random() < self.mistake_chance:
            return random.choice(open_spots)
        return self.best_move()

    def play(self):
        print("Board positions are 1 to 9 (left to right, top to bottom).")

        while True:
            move = self.computer_move()
            self.board[move] = 'X'

            print("Computer's move")
            self.display()

            if self.check_winner('X'):
                print("Computer Wins!")
                break
            if '' not in self.board:
                print("Game Draw!")
                break

            while True:
                try:
                    pos = int(input("Enter position (1-9): ")) - 1
                except ValueError:
                    print("Please enter a number from 1 to 9.")
                    continue

                if 0 <= pos <= 8 and self.board[pos] == '':
                    break
                print("Invalid or occupied position. Try again.")

            self.board[pos] = 'O'
            print("Your move:")
            self.display()

            if self.check_winner('O'):
                print("You win!")
                break
            if '' not in self.board:
                print("Game Draw!")
                break


game = TicTacToe(mistake_chance=0.2)
game.play()



# Output:
# Board positions are 1 to 9 (left to right, top to bottom).
# Computer's move

# X |   |  
# ---------
#   |   |  
# ---------
#   |   |  

# Enter position (1-9): 5
# Your move:

# X |   |  
# ---------
#   | O |  
# ---------
#   |   |  

# Computer's move

# X | X |  
# ---------
#   | O |  
# ---------
#   |   |  

# Enter position (1-9): 3
# Your move:

# X | X | O
# ---------
#   | O |  
# ---------
#   |   |  

# Computer's move

# X | X | O
# ---------
#   | O |  
# ---------
# X |   |  

# Enter position (1-9): 4
# Your move:

# X | X | O
# ---------
# O | O |  
# ---------
# X |   |  

# Computer's move

# X | X | O
# ---------
# O | O |  
# ---------
# X |   | X

# Enter position (1-9): 6
# Your move:

# X | X | O
# ---------
# O | O | O
# ---------
# X |   | X

# You win!