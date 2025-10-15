import tkinter as tk
from tkinter import ttk
import tkinter.font as tkFont
from PIL import Image, ImageTk

root = tk.Tk()
root.title("MUDO")
root.geometry("900x600")

frame1 = tk.Frame(root, width=900, height=200)
frame1.place(x=0, y=0)

frame2 = tk.Frame(root, width=300, height=400)
frame2.place(x=0, y=200)

frame3 = tk.Frame(root, width=600, height=400, bg="red")
frame3.place(x=300, y=200)

frame1_bg = tk.PhotoImage(file="bg.png")
frame1_bg_label = tk.Label(frame1, image=frame1_bg)
frame1_bg_label.place(x=0, y=0, relwidth=1, relheight=1)

frame2_bg = tk.PhotoImage(file="frame2.png")
frame2_bg_label = tk.Label(frame2, image=frame2_bg)
frame2_bg_label.place(x=0, y=0, relwidth=1, relheight=1)

frame3_bg = tk.PhotoImage(file="frame3.png")
frame3_bg_label = tk.Label(frame3, image=frame3_bg)
frame3_bg_label.place(x=0, y=0, relwidth=1, relheight=1)
frame3.tkraise()


label = tk.Label(frame1, text="Must Done Quests", font=("Dungeon Quests", 40))
label.place(x=450, y=100, anchor="center")

main_frame = tk.Frame(frame3)
side_frame = tk.Frame(frame3)
done_frame = tk.Frame(frame3)

for f in (main_frame, side_frame, done_frame):
    f.place(x=0, y=0, width=600, height=400)

main_tasks = []
side_tasks = []

def done():
    done_frame.tkraise()
    
style = ttk.Style()
style.theme_use("default")  
style.configure(
    "Quest.Horizontal.TProgressbar",
    thickness=30,        
    troughcolor="#f1d222",  
    background="#A0471E",
    
)   


main_achievement = ttk.Progressbar(done_frame, orient="horizontal", length=400, mode="determinate", style="Quest.Horizontal.TProgressbar")
main_achievement.place(x=100, y=50)
#
main_achievement["maximum"] = 40
main_achievement["value"] = 0



side_achievement = ttk.Progressbar(done_frame, orient="horizontal", length=400, mode="determinate", style="Quest.Horizontal.TProgressbar")
side_achievement.place(x=100, y=150)
#
side_achievement["maximum"] = 40
side_achievement["value"] = 0



entry_main = tk.Entry(main_frame, font=("Times New Roman", 20), bg="#F6C7A8", fg="black", selectbackground="#FFD700", width=29)
entry_main.place(x=50, y=50)
entry_main.label = tk.Label(main_frame,)

listbox_main = tk.Listbox(main_frame, font=("Times New Roman", 20), bg="#BF723F", fg="black", selectbackground="#FFD700"
, width=30, height=30)
listbox_main.place(x=50, y=100)

def main():
    main_frame.tkraise()
    refresh_main()

def refresh_main():
    listbox_main.delete(0, tk.END)
    for task in main_tasks:
        listbox_main.insert(tk.END, task)

def add_main():
    task = entry_main.get()
    if task.strip():
        main_tasks.append(task)
        listbox_main.insert(tk.END, task)
        entry_main.delete(0, tk.END)

def complete_main():
    selected = listbox_main.curselection()
    if selected:
        index = selected[0]
        listbox_main.delete(index)
        del main_tasks[index]
        if main_achievement["value"] < main_achievement["maximum"]:
            main_achievement["value"] += 1
tk.Button(main_frame, text="Add", font=("Dungeon Quests", 25), bg="#6B4226", fg="black", activebackground="#FFD700", activeforeground="black", command=add_main).place(x=400, y=100)
tk.Button(main_frame, text="Completed", font=("Dungeon Quests", 25), bg="#6B4226", fg="black", activebackground="#FFD700", activeforeground="black", command=complete_main).place(x=400, y=150)


entry_side = tk.Entry(side_frame, font=("Times New Roman", 20), bg="#F6C7A8", fg="black", selectbackground="#FFD700", width=29)
entry_side.place(x=50, y=50)

listbox_side = tk.Listbox(side_frame, font=("Times New Roman", 20), bg="#BF723F", fg="black", selectbackground="#FFD700", width=30, height=30,)
listbox_side.place(x=50, y=100)

def side():
    side_frame.tkraise()
    refresh_side()

def refresh_side():
    listbox_side.delete(0, tk.END)
    for task in side_tasks:
        listbox_side.insert(tk.END, task)

def add_side():
    task = entry_side.get()
    if task.strip():
        side_tasks.append(task)
        listbox_side.insert(tk.END, task)
        entry_side.delete(0, tk.END)

def complete_side():
    selected = listbox_side.curselection()
    if selected:
        index = selected[0]
        listbox_side.delete(index)
        del side_tasks[index]
        if side_achievement["value"] < side_achievement["maximum"]:
            side_achievement["value"] += 1
tk.Button(side_frame, text="Add", font=("Dungeon Quests", 25), bg="#CB8657", fg="black", activebackground="#FFD700", activeforeground="black", command=add_side).place(x=400, y=100)
tk.Button(side_frame, text="Completed", font=("Dungeon Quests", 25), bg="#6B4226", fg="black", activebackground="#FFD700", activeforeground="black", command=complete_side).place(x=400, y=150)


tk.Button(frame2, text="Main Quests", font=("Dungeon Quests", 25), bg="#6B4226", fg="black", activebackground="#FFD700", activeforeground="black", command=main).place(x=50, y=50)
tk.Button(frame2, text="Side Quests", font=("Dungeon Quests", 25), bg="#6B4226", fg="black", activebackground="#FFD700", activeforeground="black", command=side).place(x=50, y=150)
tk.Button(frame2, text="Achievement", font=("Dungeon Quests", 25), bg="#6B4226", fg="black", activebackground="#FFD700", activeforeground="black", command=done).place(x=40, y=250)

main()

root.mainloop()
