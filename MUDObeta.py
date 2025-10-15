import tkinter as tk 
from tkinter import ttk

root = tk.Tk()
root.title("MUDO")
root.geometry("900x600")

frame1 = tk.Frame(root, width=900, height=200)
frame1.place(x=0, y=0)

frame2 = tk.Frame(root, width=300, height=400)
frame2.place(x=0, y=200)

frame3 = tk.Frame(root, width=600, height=400)
frame3.place(x=300, y=200)

label = tk.Label(frame1, text="Must Done Quests", font=("Times New Roman", 40),)
label.place(x=450, y=100)

main_frame = tk.Frame(frame3)
side_frame = tk.Frame(frame3)
done_frame = tk.Frame(frame3)

for f in (main_frame, side_frame, done_frame):
    f.place(x=0, y=0, width=600, height=400)

main_achievement = None
side_achievement = None

def done():
    global main_achievement, side_achievement
    done_frame.tkraise()

    main_achievement = ttk.Progressbar(frame3, orient="horizontal", length=400, mode="determinate")
    main_achievement.place(x=100, y=150)
    main_achievement["maximum"] = 40
    main_achievement["value"] = 0

    side_achievement =  ttk.Progressbar(frame3, orient="horizontal", length=400, mode="determinate")
    side_achievement.place(x=100, y=350)
    side_achievement["maximum"] = 40
    side_achievement["value"] = 0

listbox = None

main_tasks = []

def main():
    global main_achievement
    global listbox

    main_frame.tkraise()

    tk.Label(frame3, text="Main Quests").place(x=50, y=20)

    entry = tk.Entry(main_frame)
    entry.place(x=50, y=100)

    listbox = tk.Listbox(main_frame)
    listbox.place(x=50, y=150)

    for task in main_tasks:
        listbox.insert(tk.END, task)

    def add():
        task = entry.get()
        if task.strip():
            main_tasks.append(task)
            listbox.insert(tk.END, task)
            entry.delete(0, tk.END)

    def delete():
        global main_achievement

        chosen = listbox.curselection()
        if chosen:
            listbox.delete(chosen[0])
            try:
                main_achievement["value"] += 1
            except (TypeError, tk.TclError):
                print("Progress bar is already destroyed.")    
    tk.Button(frame3, text="Add", command=add).place(x=300, y=200)
    tk.Button(frame3, text="Completed", command=delete).place(x=300, y=250)

side_tasks = []

def side():
    global side_achievement
    global listbox

    side_frame.tkraise()

    tk.Label(frame3, text="Side Quests").place(x=50, y=20)

    entry = tk.Entry(side_frame)
    entry.place(x=50, y=100)

    listbox = tk.Listbox(side_frame)
    listbox.place(x=50, y=150)

    for task in side_tasks:
        listbox.insert(tk.END, task)

    def add():
        task = entry.get()
        if task.strip():
            side_tasks.append(task)
            listbox.insert(tk.END, task)
            entry.delete(0, tk.END)

    def delete():
        global side_achievement

        chosen = listbox.curselection()
        if chosen:
            listbox.delete(chosen[0])
            try:
              main_achievement["value"] += 1
            except (TypeError, tk.TclError):
                print("Progress bar is already destroyed.")    
    tk.Button(frame3, text="Add", command=add).place(x=300, y=200)
    tk.Button(frame3, text="Completed", command=delete).place(x=300, y=250)



tk.Button(frame2, text="Main Quests", font= ("Times New Roman", 25), command=main).place(x=100, y=100)
tk.Button(frame2, text="Side Quests", font= ("Times New Roman", 25), command=side).place(x=100, y=200)
tk.Button(frame2, text="Achievement", font= ("Times New Roman", 25), command=done).place(x=100, y=300)

root.mainloop()

 





