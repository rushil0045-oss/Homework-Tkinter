from tkinter import *

window = Tk()

window.title("Interactive Tkinter window!")
window.geometry("400x200")
E = Text(fg="black", bg="grey", height = 1,width=50)
T = Text(fg="black", bg="grey", height = 1, width=50)
E.pack()
T.pack()
def display():
    name = E.get("1.0", END)
    name1 = T.get("1.0", END)
    greet = "Your first number is " + name + "\n"
    greet1 = "Your second number is " + name1 + "\n"
    text_box = Text(fg="black", bg="grey", height=1, width=50)
    text_box.pack()
    text_box1 = Text(fg="black", bg="grey", height=1, width=50)
    text_box1.pack()
    text_box.insert(END, greet)
    text_box1.insert(END, greet1)

B = Button(text="Submit", fg="white", bg="orange", height=1, width=10, command=display)
B.pack()

window.mainloop()