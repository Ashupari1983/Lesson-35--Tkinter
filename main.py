from tkinter import *
from datetime import date

window = Tk()
window.title("Get Today's Date")
window.geometry("400x400")

l1 = Label(text = 'Welcome!', bg = 'pink', fg = 'white', width = 400, height = 2)
l2 = Label(text = 'Enter your name:', bg = 'purple', fg = 'white', width = 20, height = 1)

t1 = Entry()
t2 = Text(height = 3)

def displaymessage():
    name = t1.get()

    m1 = "Hey "+ name + "!" + "\nToday's date is:" 
    t2.insert(END, m1)
    t2.insert(END, str(date.today()))

b1 = Button(text = 'Proceed', bg = 'pink', fg = 'white', width = 20, command = displaymessage)

l1.pack()
l2.pack()
t1.pack()
b1.pack()
t2.pack()

window.mainloop()