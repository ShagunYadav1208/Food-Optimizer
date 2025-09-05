from tkinter import *
from tkinter import ttk
import os
import customtkinter

root = Tk()
image = PhotoImage(file="S://Documents//Shagun//Amity Academics//Minor Project//Food Optimizer//test_images//2.png")
width = 754
height = 440
x = (root.winfo_screenwidth()//2)-(width//2)
y = (root.winfo_screenheight()//2)-(height//2)
root.geometry('{}x{}+{}+{}'.format(width, height, x, y))
root.overrideredirect(True)

root.config(background = "#2F6C60")

bg_label = Label(root, image = image, bg = "#2F6C60")
bg_label.place(x = 0, y = 0)

progress_label = Label(root, text = "Loading...", font = ("cascadia code", 17, "bold"), fg = "#FFFFFF", bg = "#8963F9")
progress_label.place(x = 270, y = 250)

welcome_label = Label(text = "Food Optimizer", bg = "#8963F9", font = ("cascadia code", 17, "bold"), fg = "#FFFFFF")
welcome_label.place(x = 200, y = 25)

progress = ttk.Style()
progress.theme_use('clam')
progress.configure("red.Horizontal.TProgressbar", background = "#108cff")

progress = customtkinter.CTkProgressBar(root, width = 554, progress_color = "#FFFFFF")
progress.place(x = 100, y = 420)

def top():
    root.withdraw()
    os.system("python LoginScreen.py")
    root.destroy()

i = 0

def load():
    global i
    if i <= 100:
        txt = 'Loading...' + (str(i) + '%')
        progress_label.config(text = txt)
        progress_label.after(17, load)
        progress.set(i/100)
        i += 1
    else:
        top()

load()

root.resizable(False, False)
root.mainloop()