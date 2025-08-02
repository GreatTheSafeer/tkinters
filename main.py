import tkinter
from tkinter import *
window=Tk()
window.title("sample window in tk")

window.geometry("300x300")

greeting=Label(text="hello world",fg="black",bg="white")
button=Button(text="click me",bg="white",fg="white")
input=Entry(fg="yellow",bg="white",width=50)
greeting.pack()
button.pack()
input.pack()
frame=Frame(master=window,relief=RAISED,borderwidth=5)
frame.pack()
window.mainloop()







