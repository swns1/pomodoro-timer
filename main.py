from tkinter import *
import os
import math
import winsound
os.chdir(("C:\\Python-Workspace\\Tkinter\\Productivity_Alarm"))
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
text = []
begin = None

# ---------------------------- TIMER RESET ------------------------------- # 

def reset_timer():
    global begin, reps
    window.after_cancel(begin)
    top_label.config(text="Timer", fg=GREEN)
    text.clear()
    check_mark.config(text="")
    canvas.itemconfig(timer_text, text="00:00", fill="white", font=("Courier", 30, "bold"))
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- # 

def start_timer():
    global reps
    reps += 1
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps == 1 or reps == 3 or reps == 5 or reps == 7:
        top_label.config(text="Work", fg=RED)
        timer(work_sec)
    elif reps == 2 or reps == 4 or reps == 6:
        top_label.config(text="Break", fg=YELLOW)
        timer(short_break_sec)
    elif reps == 8:
        top_label.config(text="Rest", fg=GREEN)
        timer(long_break_sec)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 

def timer(count):
    global reps, text, begin
    minutes = math.floor(count / 60)
    seconds = count % 60

    if seconds < 10:
        seconds = f"0{seconds}"

    canvas.itemconfig(timer_text, text=f"{minutes}:{seconds}")
    if count > 0:
        begin = window.after(1000, timer, count - 1)
    else:
        if reps == 1 or reps % 2 == 1:
            text.append("✓")
            check_mark.config(text=text)
        winsound.Beep(2500, 1000)
        start_timer()
    

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro Clock")
window.config(padx=100, pady=80, bg=PINK)

top_label = Label(bg=PINK)
top_label.config(text="Timer", font=("Courier", 40, "bold"), fg=GREEN)
top_label.grid(row=0, column=1)

start = Button(bg=PINK, command=start_timer)
start.config(text="Start", font=("Courier"))
start.grid(row=2, column=0)

reset = Button(bg=PINK, command=reset_timer)
reset.config(text="Reset", font=("Courier"))
reset.grid(row=2, column=2)

check_mark = Label(bg=PINK)
check_mark.config(font=("Courier", 20), fg=GREEN)
check_mark.grid(row=3, column=1)

canvas = Canvas(width=200, height=224, bg=PINK, highlightthickness=0, bd=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(102, 130, text="00:00", fill="white", font=("Courier", 30, "bold"))
canvas.grid(row=1, column=1)


window.mainloop()