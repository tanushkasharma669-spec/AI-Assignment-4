import random
import matplotlib.pyplot as plt

# Check if number placement is valid
def is_valid(board, row, col, num):
    for i in range(9):
        if board[row][i] == num:
            return False
        if board[i][col] == num:
            return False

    start_row = (row//3)*3
    start_col = (col//3)*3

    for i in range(3):
        for j in range(3):
            if board[start_row+i][start_col+j] == num:
                return False

    return True


# Backtracking solver
def solve(board):
    for row in range(9):
        for col in range(9):

            if board[row][col] == 0:

                nums = list(range(1,10))
                random.shuffle(nums)

                for num in nums:
                    if is_valid(board,row,col,num):

                        board[row][col] = num

                        if solve(board):
                            return True

                        board[row][col] = 0

                return False

    return True


# Generate random sudoku puzzle
def generate_sudoku():
    board = [[0]*9 for _ in range(9)]

    solve(board)  # generate full valid board

    # remove some numbers
    for _ in range(45):
        r = random.randint(0,8)
        c = random.randint(0,8)
        board[r][c] = 0

    return board


# Draw sudoku board
def draw(board,title):

    fig, ax = plt.subplots()

    for i in range(10):
        lw = 2 if i%3==0 else 0.8
        ax.plot([0,9],[i,i],'k',linewidth=lw)
        ax.plot([i,i],[0,9],'k',linewidth=lw)

    for i in range(9):
        for j in range(9):
            if board[i][j] != 0:
                ax.text(j+0.5,8.5-i,str(board[i][j]),
                        ha='center',va='center',fontsize=16)

    ax.set_title(title)
    ax.axis("off")
    plt.show()


# Generate puzzle
puzzle = generate_sudoku()

# Show original puzzle
draw(puzzle,"Generated Sudoku Puzzle")

# Solve puzzle
solve(puzzle)

# Show solved puzzle
draw(puzzle,"Solved Sudoku")