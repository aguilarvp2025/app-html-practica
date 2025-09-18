from tkinter import *

root = Tk()

e = Entry(root)

def suma():
    num1 = e.get(root)
    num2 = e.get(root)
    suma = num1 + num2
    label1 = Label(root,text=suma)
    label1.grid(row=0,column=0)

button_suma = Button(root, text="+",bg="Pink",fg="Black",font="14",command=suma)
button_exit = Button(root, text="Exit Program", command=root.quit)
button_suma.grid(row=1,column=1)
e.grid(row=0,column=0,columnspan=3)
button_exit.grid(row=2,column=1)

root.mainloop()