import tkinter as tk
from PIL import Image, ImageTk

root = tk.Tk()
root.geometry("800x800")

container = tk.Frame(root, width=800, height=800)
container.place(x=0, y=0)
frame3 = tk.Frame(container, width=800, height=800)
frame3.place(x=0, y=0, relwidth=1, relheight=1)
bg_image = Image.open("frame3.png").resize((800, 800))
frame3_bg = ImageTk.PhotoImage(bg_image)
bg_label = tk.Label(frame3, image=frame3_bg)
bg_label.image = frame3_bg  
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Add a test widget
entry = tk.Entry(frame3, font=("Times New Roman", 18), width=30)
entry.place(x=50, y=50)

# Raise frame3 to the front
frame3.tkraise()

root.mainloop()
