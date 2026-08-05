import turtle
import random
import time

# ── Window Setup ──────────────────────────────────────────────────────────────
wn = turtle.Screen()
wn.title("🎲 Dice Roll Simulator")
wn.bgcolor("#1a1a2e")
wn.setup(width=700, height=550)
wn.tracer(0)

# ── Dot positions for each face (1-6) on a 120x120 dice ──────────────────────
DOT_PATTERNS = {
    1: [(0, 0)],
    2: [(-30, 30), (30, -30)],
    3: [(-30, 30), (0, 0), (30, -30)],
    4: [(-30, 30), (30, 30), (-30, -30), (30, -30)],
    5: [(-30, 30), (30, 30), (0, 0), (-30, -30), (30, -30)],
    6: [(-30, 30), (30, 30), (-30, 0), (30, 0), (-30, -30), (30, -30)],
}

# ── Turtle helpers ────────────────────────────────────────────────────────────
def make_turtle(color="white", shape="square"):
    t = turtle.Turtle()
    t.speed(0)
    t.shape(shape)
    t.color(color)
    t.penup()
    t.hideturtle()
    return t

# ── Drawing functions ─────────────────────────────────────────────────────────
def draw_rect(t, x, y, w, h, color, radius=12):
    """Draw a filled rounded-ish rectangle."""
    t.goto(x, y)
    t.color(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(w)
        t.left(90)
        t.forward(h)
        t.left(90)
    t.end_fill()

canvas = turtle.Turtle()
canvas.speed(0)
canvas.penup()
canvas.hideturtle()

def draw_dice_face(cx, cy, value, face_color="#f5f0e8", dot_color="#1a1a2e"):
    """Draw a single dice at center (cx, cy) showing value."""
    canvas.color(face_color)
    canvas.penup()
    # Draw dice body (square via stamp-like approach)
    size = 60
    canvas.goto(cx - size, cy - size)
    canvas.pendown()
    canvas.fillcolor(face_color)
    canvas.begin_fill()
    for _ in range(4):
        canvas.forward(size * 2)
        canvas.left(90)
    canvas.end_fill()
    canvas.penup()

    # Draw border
    canvas.goto(cx - size, cy - size)
    canvas.pendown()
    canvas.pencolor("#c8b89a")
    canvas.pensize(3)
    for _ in range(4):
        canvas.forward(size * 2)
        canvas.left(90)
    canvas.penup()
    canvas.pensize(1)

    # Draw dots
    for dx, dy in DOT_PATTERNS[value]:
        canvas.goto(cx + dx, cy + dy)
        canvas.dot(14, dot_color)

def clear_area():
    canvas.clear()

# ── Text turtles ──────────────────────────────────────────────────────────────
title_t = make_turtle()
title_t.goto(0, 230)
title_t.showturtle()
title_t.hideturtle()

info_t = make_turtle()
result_t = make_turtle()
stats_t = make_turtle()
prompt_t = make_turtle()

def write_centered(t, x, y, text, font=("Courier", 14, "normal"), color="white"):
    t.goto(x, y)
    t.color(color)
    t.clear()
    t.write(text, align="center", font=font)

# ── Game State ────────────────────────────────────────────────────────────────
roll_count   = 0
total_sum    = 0
history      = []   # list of (d1, d2) tuples
num_dice     = 2    # default: 2 dice

# ── Draw static UI ────────────────────────────────────────────────────────────
def draw_ui():
    write_centered(title_t, 0, 235,
                   "DICE ROLL SIMULATOR",
                   font=("Courier", 22, "bold"), color="#f0c040")
    write_centered(prompt_t, 0, -235,
                   "[ R ] Roll   [ 1 ] One Die   [ 2 ] Two Dice   [ H ] History   [ Q ] Quit",
                   font=("Courier", 11, "normal"), color="#888899")

def update_stats():
    avg = round(total_sum / roll_count, 2) if roll_count else 0
    write_centered(stats_t, 0, -195,
                   f"Rolls: {roll_count}    Total Sum: {total_sum}    Average: {avg}",
                   font=("Courier", 12, "normal"), color="#a0a0c0")

# ── Roll animation ────────────────────────────────────────────────────────────
def animate_roll(positions):
    """Flash random dice faces before settling."""
    for _ in range(8):
        clear_area()
        for cx, cy in positions:
            draw_dice_face(cx, cy, random.randint(1, 6),
                           face_color="#ddd8cc", dot_color="#555566")
        wn.update()
        time.sleep(0.06)

# ── Main roll logic ───────────────────────────────────────────────────────────
def roll():
    global roll_count, total_sum

    if num_dice == 1:
        positions = [(0, 30)]
    else:
        positions = [(-110, 30), (110, 30)]

    animate_roll(positions)

    values = [random.randint(1, 6) for _ in range(num_dice)]
    total  = sum(values)
    roll_count += 1
    total_sum  += total
    history.append(tuple(values))

    # Draw final faces
    clear_area()
    for i, (cx, cy) in enumerate(positions):
        draw_dice_face(cx, cy, values[i])

    # Result text
    if num_dice == 1:
        msg = f"Rolled: {values[0]}"
    else:
        msg = f"Rolled: {values[0]} + {values[1]} = {total}"
    write_centered(result_t, 0, -140,
                   msg, font=("Courier", 18, "bold"), color="#f0c040")

    update_stats()
    wn.update()

# ── History display ───────────────────────────────────────────────────────────
def show_history():
    clear_area()
    result_t.clear()
    lines = history[-10:]  # show last 10
    y = 160
    write_centered(info_t, 0, y + 30,
                   "── Last 10 Rolls ──",
                   font=("Courier", 14, "bold"), color="#f0c040")
    for i, vals in enumerate(reversed(lines)):
        s = " + ".join(str(v) for v in vals) + f" = {sum(vals)}"
        t2 = make_turtle()
        t2.goto(0, y - i * 28)
        t2.color("#c0c8e8")
        t2.write(f"#{roll_count - i}:  {s}",
                 align="center", font=("Courier", 13, "normal"))
    wn.update()

# ── Key bindings ──────────────────────────────────────────────────────────────
def set_one():
    global num_dice
    num_dice = 1
    clear_area()
    result_t.clear()
    info_t.clear()
    write_centered(info_t, 0, 150,
                   "Mode: 1 Die", font=("Courier", 13, "normal"), color="#80e0a0")
    wn.update()

def set_two():
    global num_dice
    num_dice = 2
    clear_area()
    result_t.clear()
    info_t.clear()
    write_centered(info_t, 0, 150,
                   "Mode: 2 Dice", font=("Courier", 13, "normal"), color="#80e0a0")
    wn.update()

def quit_game():
    wn.bye()

wn.listen()
wn.onkeypress(roll,         "r")
wn.onkeypress(roll,         "R")
wn.onkeypress(set_one,      "1")
wn.onkeypress(set_two,      "2")
wn.onkeypress(show_history, "h")
wn.onkeypress(show_history, "H")
wn.onkeypress(quit_game,    "q")
wn.onkeypress(quit_game,    "Q")

# ── Start ──────────────────────────────────────────────────────────────────────
draw_ui()
update_stats()
write_centered(info_t, 0, 30,
               "Press  R  to Roll!", font=("Courier", 16, "bold"), color="#a0b0ff")
wn.update()
turtle.mainloop()