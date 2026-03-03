import turtle

# --- SETUP ---
screen = turtle.Screen()
# Increased height to 800 to give the text its own space at the top
screen.setup(600, 800) 
screen.title("Tic-Tac-Toe: Player 1 vs Player 2")
screen.tracer(0) 

drawer = turtle.Turtle()
drawer.hideturtle()
drawer.pensize(5)

status = turtle.Turtle()
status.hideturtle()
status.penup()

board = [" " for _ in range(9)]
current_player = "X"
game_active = True

# Center coordinates for each cell
coords = [
    (-200, 200), (0, 200), (200, 200),
    (-200, 0),   (0, 0),   (200, 0),
    (-200, -200),(0, -200),(200, -200)
]

def update_status(message=None):
    status.clear()
    # Positioned at 330 (above the grid which ends at 300)
    status.goto(0, 330) 
    if message:
        status.pencolor("black")
        status.write(message, align="center", font=("Arial", 22, "bold"))
    else:
        p_num = "1" if current_player == "X" else "2"
        color = "blue" if current_player == "X" else "red"
        status.pencolor(color)
        status.write(f"PLAYER {p_num}'S TURN ({current_player})", 
                     align="center", font=("Arial", 20, "bold"))
    screen.update()

def draw_grid():
    drawer.pencolor("black")
    # Vertical lines
    for x in [-100, 100]:
        drawer.penup(); drawer.goto(x, 300); drawer.pendown(); drawer.goto(x, -300)
    # Horizontal lines
    for y in [-100, 100]:
        drawer.penup(); drawer.goto(-300, y); drawer.pendown(); drawer.goto(300, y)
    screen.update()

def draw_x(x, y):
    drawer.pencolor("blue")
    drawer.pensize(7)
    drawer.penup(); drawer.goto(x - 60, y + 60); drawer.pendown(); drawer.goto(x + 60, y - 60)
    drawer.penup(); drawer.goto(x + 60, y + 60); drawer.pendown(); drawer.goto(x - 60, y - 60)

def draw_o(x, y):
    drawer.pencolor("red")
    drawer.pensize(7)
    drawer.penup(); drawer.goto(x, y - 70); drawer.pendown(); drawer.circle(70)

def draw_winning_line(indices):
    start_pos = coords[indices[0]]
    end_pos = coords[indices[2]]
    drawer.pencolor("green")
    drawer.pensize(10)
    drawer.penup()
    drawer.goto(start_pos)
    drawer.pendown()
    drawer.goto(end_pos)
    screen.update()

def check_win():
    win_patterns = [
        [0,1,2], [3,4,5], [6,7,8], # Rows
        [0,3,6], [1,4,7], [2,5,8], # Cols
        [0,4,8], [2,4,6]           # Diagonals
    ]
    for p in win_patterns:
        if board[p[0]] == board[p[1]] == board[p[2]] != " ":
            return p
    return None

def play(x, y):
    global current_player, game_active
    if not game_active: return

    # Check if the click is within the grid boundaries
    if x < -300 or x > 300 or y < -300 or y > 300:
        return

    col = int((x + 300) // 200)
    row = int((300 - y) // 200)
    index = row * 3 + col

    if 0 <= index < 9 and board[index] == " ":
        board[index] = current_player
        cx, cy = coords[index]
        
        if current_player == "X":
            draw_x(cx, cy)
            win = check_win()
            if win:
                draw_winning_line(win)
                update_status("WINNER: PLAYER 1 (X)!")
                game_active = False
            else:
                current_player = "O"
                update_status()
        else:
            draw_o(cx, cy)
            win = check_win()
            if win:
                draw_winning_line(win)
                update_status("WINNER: PLAYER 2 (O)!")
                game_active = False
            else:
                current_player = "X"
                update_status()
            
        if " " not in board and game_active:
            update_status("GAME OVER: IT'S A DRAW!")
            game_active = False

# --- RUN ---
draw_grid()
update_status()
screen.onclick(play)
screen.listen()
screen.mainloop()