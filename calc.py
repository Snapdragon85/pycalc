import tkinter as tk
import tkinter.font as tkFont
from tkinter import *
import time

first = ""
second = ""
third = ""
fourth = ""
fifth = ""
answer = 0
decimal = False
after_equals = False

def reset():
    output.delete(0, tk.END)
    output.insert(0, "")
    
root = tk.Tk()
root.title("Calculator")
root.geometry("620x650")
root.resizable(False, False)

pixel_image = tk.PhotoImage(width=1, height=1)

button0 = tk.Button(root, text="0", image=pixel_image, width=245, height=125, compound="c", command=lambda: add_digit(0))
button1 = tk.Button(root, text="1", image=pixel_image, width=120, height=125, compound="c", command=lambda: add_digit(1))
button2 = tk.Button(root, text="2", image=pixel_image, width=120, height=125, compound="c", command=lambda: add_digit(2))
button3 = tk.Button(root, text="3", image=pixel_image, width=120, height=125, compound="c", command=lambda: add_digit(3))
button4 = tk.Button(root, text="4", image=pixel_image, width=120, height=125, compound="c", command=lambda: add_digit(4))
button5 = tk.Button(root, text="5", image=pixel_image, width=120, height=125, compound="c", command=lambda: add_digit(5))
button6 = tk.Button(root, text="6", image=pixel_image, width=120, height=125, compound="c", command=lambda: add_digit(6))
button7 = tk.Button(root, text="7", image=pixel_image, width=120, height=125, compound="c", command=lambda: add_digit(7))
button8 = tk.Button(root, text="8", image=pixel_image, width=120, height=125, compound="c", command=lambda: add_digit(8))
button9 = tk.Button(root, text="9", image=pixel_image, width=120, height=125, compound="c", command=lambda: add_digit(9))
buttondec = tk.Button(root, text=".", image=pixel_image, width=120, height=125, compound="c", command=lambda: add_decimal())
buttoneq = tk.Button(root, text="=", image=pixel_image, width=240, height=125, compound="c", command=lambda: out())
buttonreset = tk.Button(root, text="C/CA", image=pixel_image, width=240, height=125, compound="c", command = reset)
buttonadd = tk.Button(root, text="+", image=pixel_image, width=120, height=125, compound="c", command=lambda: add())
buttonsub = tk.Button(root, text="-", image=pixel_image, width=120, height=125, compound="c", command=lambda: sub())
buttonmult = tk.Button(root, text="*", image=pixel_image, width=120, height=125, compound="c", command=lambda: mult())
buttondiv = tk.Button(root, text="/", image=pixel_image, width=120, height=125, compound="c", command=lambda: div())
buttonexit = tk.Button(root, text="quit", image=pixel_image, width=120, height = 50, compound="c", command=lambda: root.destroy())

button0.pack(pady=10)
button1.pack(pady=10)
button2.pack(pady=10)
button3.pack(pady=10)
button4.pack(pady=10)
button5.pack(pady=10)
button6.pack(pady=10)
button7.pack(pady=10)
button8.pack(pady=10)
button9.pack(pady=10)
buttondec.pack(pady=10)
buttoneq.pack(pady=10)
buttonreset.pack(pady=10)
buttonadd.pack(pady=10)
buttonsub.pack(pady=10)
buttonmult.pack(pady=10)
buttondiv.pack(pady=10)
buttonexit.pack(pady=10)


column1 = 0
column2 = 125
column3 = 250
column4 = 375
column5 = 500
row1 = 118
row2 = 250
row3 = 382
row4 = 515

button0.place(x=column1, y=row4)
button1.place(x=column1, y=row3)
button2.place(x=column2, y=row3)
button3.place(x=column3, y=row3)
button4.place(x=column1, y=row2)
button5.place(x=column2, y=row2)
button6.place(x=column3, y=row2)
button7.place(x=column1, y=row1)
button8.place(x=column2, y=row1)
button9.place(x=column3, y=row1)
buttondec.place(x=column3, y=row4)
buttoneq.place(x=column4, y=row4)
buttonreset.place(x=column4, y=row1)
buttonadd.place(x=column4, y=row2)
buttonsub.place(x=column5, y=row2)
buttonmult.place(x=column4, y=row3)
buttondiv.place(x=column5, y=row3)
buttonexit.place(x=0, y=60)



output = tk.Entry(root, font=("Arial", 40), justify="right")
output.pack()

def add_digit(digit):
    global after_equals
    if after_equals:
        output.delete(0, tk.END)
        after_equals = False
        
    output.insert(tk.END, str(digit))
    
def add_decimal():
    global decimal
    if not decimal:
        output.insert(tk.END, ".")
        decimal = True
        
def add():
    global decimal, after_equals
    output.insert(tk.END, "+")
    decimal = False
    after_equals = False
def sub():
    global decimal, after_equals
    output.insert(tk.END, "-")
    decimal = False
    after_equals = False
def mult():
    global decimal, after_equals
    output.insert(tk.END, "*")
    decimal = False
    after_equals = False
def div():
    global decimal, after_equals
    output.insert(tk.END, "/")
    decimal = False
    after_equals = False
     
def out():
    outp = output.get()
    if ("+" in outp):
        equation = outp.split("+")
        print(equation)
        first = equation[0]
        second = equation[1]

        num1 = float(first)
        num2 = float(second)
        print(num1)
        answer = num1 + num2
        output.delete(0, tk.END)
        output.insert(tk.END, answer)
    elif ("-" in outp):
        equation = outp.split("-")
        print(equation)
        first = equation[0]
        second = equation[1]

        num1 = float(first)
        num2 = float(second)
        print(num1)
        answer = num1 - num2
        output.delete(0, tk.END)
        output.insert(tk.END, answer)
    elif ("*" in outp):
        equation = outp.split("*")
        print(equation)
        first = equation[0]
        second = equation[1]

        num1 = float(first)
        num2 = float(second)
        print(num1)
        answer = num1 * num2
        output.delete(0, tk.END)
        output.insert(tk.END, answer)
    elif ("/" in outp):
        equation = outp.split("/")
        print(equation)
        first = equation[0]
        second = equation[1]

        num1 = float(first)
        num2 = float(second)
        print(num1)
        if (num2 == 0):
            output.delete(0, tk.END)
            output.insert(tk.END, "ERROR: DIV BY 0")
        else:
            answer = num1 / num2
            output.delete(0, tk.END)
            output.insert(tk.END, answer)
    global decimal
    global after_equals
    after_equals = True
    decimal = False
    

root.mainloop()
