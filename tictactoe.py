import tkinter
from tkinter import font

from click import command
from sklearn.calibration import column_or_1d

# Define the players
playerX = "X"
playerO = "O"


def set_tile(row, column):
    global curr_player

    if game_over:
        return
    if board[row][column]["text"] != "":
        return

    board[row][column]["text"] = curr_player

    if curr_player == playerO:
        curr_player = playerX
    else:
        curr_player = playerO

    label["text"] = curr_player + "'s turn"
    check_winner()


def check_winner():
    global turns, game_over
    turns += 1

    for row in range(3):
        if (
            board[row][0]["text"] == board[row][1]["text"] == board[row][2]["text"]
            and board[row][0]["text"] != ""
        ):
            label.config(
                text=board[row][0]["text"] + " is the winner!",
                foreground=color_red,
            )
            for column in range(3):
                board[row][column].config(foreground=color_white, background=color_gray)
            game_over = True
            return

    for column in range(3):
        for row in range(3):
            if (
                board[0][column]["text"]
                == board[1][column]["text"]
                == board[2][column]["text"]
                and board[0][column]["text"] != ""
            ):
                label.config(
                    text=board[row][0]["text"] + " is the winner!",
                    foreground=color_red,
                )
                for column in range(3):
                    board[row][column].config(
                        foreground=color_white, background=color_gray
                    )
                game_over = True
                return

    if (
        board[0][0]["text"] == board[1][1]["text"] == board[2][2]["text"]
        and board[0][0]["text"] != ""
    ):
        label.config(text=board[0][0]["text"] + " is the winner!", foreground=color_red)
        for i in range(3):
            board[i][i].config(foreground=color_white, background=color_gray)
        game_over = True
        return

    if (
        board[0][2]["text"] == board[1][1]["text"] == board[2][0]["text"]
        and board[0][2]["text"] != ""
    ):
        label.config(text=board[0][2]["text"] + " is the winner!", foreground=color_red)
        board[0][2].config(foreground=color_white, background=color_gray)
        board[1][1].config(foreground=color_white, background=color_gray)
        board[2][0].config(foreground=color_white, background=color_gray)
        game_over = True
        return

    # tie
    if turns == 9:
        game_over = True
        label.config(text="Tie!", foreground=color_red)


def new_game():
    global turns, game_over

    turns = 0
    game_over = False

    label.config(text=curr_player + "'s turn", foreground=color_red)
    for row in range(3):
        for column in range(3):
            board[row][column].config(
                text="", foreground=color_white, background=color_gray
            )


curr_player = playerX
# Define the board
board = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
# Choose colors
color_white = "#f6f7eb"
color_red = "#e94f37"
color_gray = "#393e41"
color_blue = "#003049"

turns = 0
game_over = False
# Create a Window
window = tkinter.Tk()
window.title("Tic Tac Toe")
window.resizable(False, False)  # Diable resizing

frame = tkinter.Frame(window)  # Frame inside the window
label = tkinter.Label(
    frame,
    text=curr_player + "'s turn",
    font=("Consolas", 20),
    background=color_gray,
    foreground=color_red,
)

label.grid(
    row=0, column=0, columnspan=3, sticky="we"
)  # Make the X's turn label stretch across

for row in range(3):
    for column in range(3):
        board[row][column] = tkinter.Button(
            frame,
            text="",
            font=("Consolas", 50, "bold"),
            background=color_gray,
            foreground=color_white,
            width=4,
            height=1,
            command=lambda row=row, column=column: set_tile(row, column),
        )
        board[row][column].grid(row=row + 1, column=column)
# restart button
button = tkinter.Button(
    frame,
    text="restart",
    font=("Consolas", 20),
    background=color_gray,
    command=new_game,
    foreground=color_red,
)
button.grid(row=4, column=0, columnspan=3, sticky="we")

frame.pack()
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_width / 2))

# format the window with w*h + x+y
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")
window.mainloop()
# Keep the window active
