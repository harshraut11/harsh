import tkinter as tk
import time

# ── Window ────────────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Stopwatch")
root.geometry("340x280")
root.resizable(False, False)
root.configure(bg="#1e1e2e")

# ── State ─────────────────────────────────────────────────────────────────────
running   = False
start_time = 0
elapsed   = 0
laps      = []

# ── Time formatter ────────────────────────────────────────────────────────────
def format_time(seconds):
    mins  = int(seconds // 60)
    secs  = int(seconds % 60)
    millis = int((seconds % 1) * 100)
    return f"{mins:02}:{secs:02}.{millis:02}"

# ── Update display every 30ms ─────────────────────────────────────────────────
def update():
    if running:
        total = elapsed + (time.time() - start_time)
        time_label.config(text=format_time(total))
    root.after(30, update)

# ── Button actions ────────────────────────────────────────────────────────────
def start_stop():
    global running, start_time, elapsed
    if not running:
        start_time = time.time()
        running = True
        btn_start.config(text="Stop", bg="#f38ba8")
    else:
        elapsed += time.time() - start_time
        running = False
        btn_start.config(text="Start", bg="#a6e3a1")

def reset():
    global running, elapsed, laps
    running = False
    elapsed = 0
    laps    = []
    time_label.config(text="00:00.00")
    btn_start.config(text="Start", bg="#a6e3a1")
    lap_text.config(state="normal")
    lap_text.delete("1.0", tk.END)
    lap_text.config(state="disabled")

def lap():
    if running or elapsed > 0:
        total = elapsed + (time.time() - start_time if running else 0)
        laps.append(total)
        lap_text.config(state="normal")
        lap_text.insert(tk.END, f"  Lap {len(laps):02}:  {format_time(total)}\n")
        lap_text.config(state="disabled")
        lap_text.see(tk.END)

# ── UI Elements ───────────────────────────────────────────────────────────────
tk.Label(root, text="STOPWATCH", bg="#1e1e2e",
         fg="#cdd6f4", font=("Courier", 13, "bold")).pack(pady=(18, 0))

time_label = tk.Label(root, text="00:00.00", bg="#1e1e2e",
                      fg="#89dceb", font=("Courier", 42, "bold"))
time_label.pack(pady=8)

btn_frame = tk.Frame(root, bg="#1e1e2e")
btn_frame.pack()

btn_start = tk.Button(btn_frame, text="Start", width=7, bg="#a6e3a1",
                      fg="#1e1e2e", font=("Courier", 11, "bold"),
                      relief="flat", command=start_stop)
btn_start.grid(row=0, column=0, padx=6)

tk.Button(btn_frame, text="Lap", width=7, bg="#fab387",
          fg="#1e1e2e", font=("Courier", 11, "bold"),
          relief="flat", command=lap).grid(row=0, column=1, padx=6)

tk.Button(btn_frame, text="Reset", width=7, bg="#585b70",
          fg="#cdd6f4", font=("Courier", 11, "bold"),
          relief="flat", command=reset).grid(row=0, column=2, padx=6)

lap_text = tk.Text(root, height=4, bg="#181825", fg="#cba6f7",
                   font=("Courier", 10), relief="flat",
                   state="disabled", bd=0)
lap_text.pack(fill="x", padx=20, pady=(10, 0))

# ── Start loop ────────────────────────────────────────────────────────────────
update()
root.mainloop()