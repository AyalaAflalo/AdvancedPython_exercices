from tkinter import *
from tkinter import Button

num1 = 0
num2 = 0
op = ""


def delete():
    global num1
    global num2
    global op
    var.set("")
    num1=0
    num2=0
    op=""

def write(value):
    global num1
    global num2
    global op
    if type(value) == int:
        if op == "":
            num1 = num1 + value
        else:
            num2 = num2 + value
    else:
        if op == "":
            op = value
        elif value == "=":
            endOperation()
    if value != "=":
        var.set(var.get() + str(value))


def endOperation():
    global num1
    global num2
    global op
    var.set("")
    if op == '+':
        x = num1 + num2
        var.set(str(x))
    elif op == '-':
        x = num1 - num2
        var.set(str(x))
    elif op == '*':
        x = num1 * num2
        var.set(str(x))
    elif op == '/':
        x = num1 / num2
        var.set(str(x))


root = Tk()
root.title("Calculate")
root.geometry("300x300+400+300")

var = StringVar()

e = Entry(root,
          text=var,
          width=30,
          highlightthickness=2,
          highlightbackground="#8EE5EE").pack(fill=Y, padx=25, pady=5)

operation = ['+', '-', '*', '/', '=']
count = 0

border = LabelFrame(root)
Button(border, text=0, command=lambda: write(0)).pack(side=LEFT, fill=Y, padx=5, pady=5)
Button(border, text=1, command=lambda: write(1)).pack(side=LEFT, fill=Y, padx=5, pady=5)
Button(border, text=2, command=lambda: write(2)).pack(side=LEFT, fill=Y, padx=5, pady=5)
border.pack(fill=Y, padx=10, pady=3)

border = LabelFrame(root)
Button(border, text=3, command=lambda: write(3)).pack(side=LEFT, fill=Y, padx=5, pady=5)
Button(border, text=4, command=lambda: write(4)).pack(side=LEFT, fill=Y, padx=5, pady=5)
Button(border, text=5, command=lambda: write(5)).pack(side=LEFT, fill=Y, padx=5, pady=5)
border.pack(fill=Y, padx=10, pady=3)

border = LabelFrame(root)
Button(border, text=6, command=lambda: write(6)).pack(side=LEFT, fill=Y, padx=5, pady=5)
Button(border, text=7, command=lambda: write(7)).pack(side=LEFT, fill=Y, padx=5, pady=5)
Button(border, text=8, command=lambda: write(8)).pack(side=LEFT, fill=Y, padx=5, pady=5)
border.pack(fill=Y, padx=10, pady=3)

border = LabelFrame(root)
Button(border, text=9, command=lambda: write(8)).pack(side=LEFT, fill=Y, padx=5, pady=5)
Button(border, text='+', command=lambda: write("+")).pack(side=LEFT, fill=Y, padx=5, pady=5)
Button(border, text='-', command=lambda: write('-')).pack(side=LEFT, fill=Y, padx=5, pady=5)
border.pack(fill=Y, padx=10, pady=3)

border = LabelFrame(root)
Button(border, text='*', command=lambda: write('*')).pack(side=LEFT, fill=Y, padx=5, pady=5)
Button(border, text='/', command=lambda: write('/')).pack(side=LEFT, fill=Y, padx=5, pady=5)
Button(border, text='=', command=lambda: write('=')).pack(side=LEFT, fill=Y, padx=5, pady=5)
border.pack(fill=Y, padx=10, pady=3)



Button(root, text='Delete all', command=delete).pack(side=LEFT, fill=Y, padx=5, pady=5)

root.mainloop()
