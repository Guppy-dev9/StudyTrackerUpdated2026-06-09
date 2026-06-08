# ---------------- imports ---------------- #
import tkinter as tk
from tkinter import PhotoImage
from pomodoro import Pomodoro
from timer import Timer
import datetime

pomodoro = Pomodoro()
timer = Timer()

# ---------------- Window ---------------- #
window = tk.Tk()
window.title("My Progress Tracker")
window.attributes("-topmost", True)
window.geometry("300x300+1610+750")

# ---------------- images ---------------- #
calendar_bg = PhotoImage(file=r"C:\Users\RebeccaM\PycharmProjects\StudyTracker\Images\Calendar.png")
options_bg = PhotoImage(file=r"C:\Users\RebeccaM\PycharmProjects\StudyTracker\Images\Options_Page.png")
timer_bg = PhotoImage(file=r"C:\Users\RebeccaM\PycharmProjects\StudyTracker\Images\Timer_Pomodoro.png")
back_img = PhotoImage(file=r"C:\Users\RebeccaM\PycharmProjects\StudyTracker\Images\back_button.png")
start_img = PhotoImage(file=r"C:\Users\RebeccaM\PycharmProjects\StudyTracker\Images\Start_Button.png")
pause_img = PhotoImage(file=r"C:\Users\RebeccaM\PycharmProjects\StudyTracker\Images\Pause_Button.png")
reset_img = PhotoImage(file=r"C:\Users\RebeccaM\PycharmProjects\StudyTracker\Images\Reset_Button.png")
save_img = PhotoImage(file=r"C:\Users\RebeccaM\PycharmProjects\StudyTracker\Images\Save_Button.png")

# ---------------- elements ---------------- #
canvas = tk.Canvas(window, width=300, height=300)
canvas.pack()
bg = canvas.create_image(150,150, image=options_bg)
title = canvas.create_text(150, 15, text="What would you like to do?", font=("Times New Roman", 10, "bold"))

# ---------------- time formatter ---------------- #
def format_time(total_seconds):
    total_seconds = int(total_seconds)
    hours = total_seconds // 3600
    minutes = (total_seconds %3600) // 60
    seconds = total_seconds % 60

    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    else:
        return f"{minutes:02d}:{seconds:02d}"

# ---------------- pomodoro time formatter ---------------- #
def pomodoro_format_time():
    minutes = int(pomodoro.current_duration) // 60
    seconds = int(pomodoro.current_duration) % 60
    return f"{minutes:02d}:{seconds:02d}"

# ---------------- data logging ---------------- #
def save_session_time():
    total_seconds = int(timer.get_time())
    if total_seconds > 0:
        current_date = datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
        try:
            with open("session_data", "a") as file:
                file.write(f"{current_date}:\n{format_time(total_seconds)}\n")
        except IOError:
            with open("session_data", "w") as file:
                file.write(f"{current_date}:\n{format_time(total_seconds)}\n")

# ---------------- update pomodoro loop ---------------- #
def update_pomodoro():
    pomodoro.tick()
    formatted_string = pomodoro_format_time()
    canvas.itemconfig(pomodoro_time_display, text=formatted_string)
    window.after(1000, update_pomodoro)

# ---------------- update clock loop ---------------- #
def update_clock():
    current_time = timer.get_time()
    formatted_string = format_time(current_time)
    canvas.itemconfig(time_display, text=formatted_string)
    window.after(200, update_clock)

# ---------------- button actions ---------------- #
def click_start():
    timer.start()
def click_pause():
    timer.pause()
def click_reset():
    timer.reset()
    canvas.itemconfig(time_display, text="00:00s")
def click_save():
    save_session_time()

def pomodoro_click_start():
    pomodoro.pomodoro_start()
def pomodoro_click_pause():
    pomodoro.pomodoro_pause()
def pomodoro_click_reset():
    pomodoro.pomodoro_reset()
    canvas.itemconfig(time_display, text="25:00")


# ---------------- pomodoro page ---------------- #
def pomodoro_page():
    canvas.itemconfig(pomodoro_btn_window, state="hidden")
    canvas.itemconfig(timer_btn_window, state="hidden")
    canvas.itemconfig(overview_button_window, state="hidden")
    canvas.itemconfig(bg, image=timer_bg)
    canvas.itemconfig(title, text="Pomodoro")
    canvas.itemconfig(back_button_window, state="normal")
    canvas.itemconfig(save_button_window, state="normal")
    canvas.itemconfig(pause_button_window, state="normal")
    canvas.itemconfig(reset_button_window, state="normal")
    canvas.itemconfig(start_button_window, state="normal")
    canvas.itemconfig(pomodoro_time_display, state="normal")

# ---------------- timer page ---------------- #
def timer_page():
    canvas.itemconfig(pomodoro_btn_window, state="hidden")
    canvas.itemconfig(timer_btn_window, state="hidden")
    canvas.itemconfig(overview_button_window, state="hidden")
    canvas.itemconfig(bg, image=timer_bg)
    canvas.itemconfig(title, text="Timer")
    canvas.itemconfig(back_button_window, state="normal")
    canvas.itemconfig(save_button_window, state="normal")
    canvas.itemconfig(pause_button_window, state="normal")
    canvas.itemconfig(reset_button_window, state="normal")
    canvas.itemconfig(start_button_window, state="normal")
    canvas.itemconfig(time_display, state="normal")

# ---------------- options page ---------------- #
def back_page():
    canvas.itemconfig(pomodoro_btn_window, state="normal")
    canvas.itemconfig(timer_btn_window, state="normal")
    canvas.itemconfig(overview_button_window, state="normal")
    canvas.itemconfig(back_button_window, state="hidden")
    canvas.itemconfig(start_button_window, state="hidden")
    canvas.itemconfig(pause_button_window, state="hidden")
    canvas.itemconfig(reset_button_window, state="hidden")
    canvas.itemconfig(time_display, state="hidden")
    canvas.itemconfig(bg, image=options_bg)
    timer.reset()

# ---------------- overview page ---------------- #
def overview_page():
    canvas.itemconfig(pomodoro_btn_window, state="hidden")
    canvas.itemconfig(timer_btn_window, state="hidden")
    canvas.itemconfig(overview_button_window, state="hidden")
    canvas.itemconfig(bg, image=calendar_bg)
    canvas.itemconfig(title, text="Overview")
    canvas.itemconfig(back_button_window, state="normal")

# ---------------- buttons ---------------- #
pomodoro_button = tk.Button(window, text="Pomodoro", width=20, command=pomodoro_page)
timer_button = tk.Button(window, text="Timer", width=20, command=timer_page)
overview_button = tk.Button(window, text="Overview", width=20, command=overview_page)
back_button = tk.Button(window, image=back_img, command=back_page)
start_button = tk.Button(window, image=start_img, command=click_start)
pause_button = tk.Button(window, image=pause_img, command=click_pause)
reset_button = tk.Button(window, image=reset_img, command=click_reset)
save_button = tk.Button(window, image=save_img, command=click_save)

pomodoro_start_button = tk.Button(window, image=start_img, command=pomodoro_click_start)
pomodoro_pause_button = tk.Button(window, image=pause_img, command=pomodoro_click_pause)
pomodoro_reset_button = tk.Button(window, image=reset_img, command=pomodoro_click_reset)

pomodoro_btn_window = canvas.create_window(150, 80, window=pomodoro_button, state="normal")
timer_btn_window = canvas.create_window(150, 150, window=timer_button, state="normal")
overview_button_window = canvas.create_window(150, 220, window=overview_button, state="normal")
back_button_window = canvas.create_window(12, 15, window=back_button, state="hidden")
start_button_window = canvas.create_window(285, 285, window=start_button, state="hidden")
pause_button_window = canvas.create_window(12, 285, window=pause_button, state="hidden")
reset_button_window = canvas.create_window(150, 285, window=reset_button, state="hidden")
save_button_window = canvas.create_window(285, 15, window=save_button, state="hidden")
time_display = canvas.create_text(150, 150, text="00:00s", font=("Times New Roman", 24, "bold"), state="hidden")

pomodoro_pause_button_window = canvas.create_window(12, 285, window=pomodoro_pause_button, state="hidden")
pomodoro_reset_button_window = canvas.create_window(150, 285, window=pomodoro_reset_button, state="hidden")
pomodoro_start_button_window = canvas.create_window(285, 285, window=pomodoro_start_button, state="hidden")
pomodoro_time_display = canvas.create_text(150, 150, text="00:00", font=("Times New Roman", 24, "bold"), state="hidden")

update_clock()
update_pomodoro()

window.mainloop()
