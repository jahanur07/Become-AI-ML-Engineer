import tkinter as tk

window = tk.Tk()

window.title("My Applicatin")
lable = tk.Label(text = "Hello World ... \n \n\n\n fucking crazy this one ", font=("Times New Roman",20,"bold"))

window.minsize(width= 400,height = 200)

lable.pack()

window.mainloop()