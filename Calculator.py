import tkinter as tk
from tkinter import ttk

import re

window =  tk.Tk()
window.title("Calculator")
window.configure(background = "#F0F0F0")


def click(number):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(number))

def delete():
    u = entry.get()
    last_char = u[:-1]
    entry.delete(0, tk.END)
    entry.insert(0, last_char)

def clear():
    entry.delete(0, tk.END)

def calculate():

    current = entry.get()
    try:
            result = eval(current)
            entry.delete(0, tk.END)
            entry.insert(0, str(result))
    except Exception as e:
            entry.delete(0, tk.END)

def decimal():
    expression = entry.get()
    numbers_list = re.split(r"[+\-*/]", expression)
    last_number = numbers_list[-1]
    if "." in last_number:
        pass
    else:
        click(".")

def power():
    expression = entry.get()
    if expression.endswith("**"):
        return
    else:
        click("**")

FONT = ("Courier", 10, "bold")






entry = tk.Entry(window, width=20, font=("Courier", 35), justify="right")
entry.grid(row=0, column=0, columnspan=5, padx=3, pady=10)

button_1 = tk.Button(window, text="1", width=20, font=FONT, height=4,bg="#FFFFFF", command=lambda: click(1))
button_1.grid(row=1, column=0, padx=3, pady=10)

button_2 = tk.Button(window, text="2", width=20, font=FONT, height=4,bg="#FFFFFF", command=lambda: click(2))
button_2.grid(row=1, column=1, padx=3, pady=10)

button_3 = tk.Button(window, text="3", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click(3))
button_3.grid(row=1, column=2, padx=3, pady=10)

button_4 = tk.Button(window, text="4", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click(4))
button_4.grid(row=2, column=0, padx=3, pady=10)

button_5 = tk.Button(window, text="5", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click(5))
button_5.grid(row=2, column=1, padx=3, pady=10)

button_6 = tk.Button(window, text="6", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click(6))
button_6.grid(row=2, column=2, padx=3, pady=10)

button_7 = tk.Button(window, text="7", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click(7))
button_7.grid(row=3, column=0, padx=3, pady=10)

button_8 = tk.Button(window, text="8", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click(8))
button_8.grid(row=3, column=1, padx=3, pady=10)

button_9 = tk.Button(window, text="9", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click(9))
button_9.grid(row=3, column=2, padx=3, pady=10)

button_0 = tk.Button(window, text="0", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click(0))
button_0.grid(row=4, column=1, padx=3, pady=10)

button_minus = tk.Button(window, text="-", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click("-"))
button_minus.grid(row=1, column=3, padx=3, pady=10)

button_plus = tk.Button(window, text="+", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click("+"))
button_plus.grid(row=2, column=3, padx=3, pady=10)

button_times = tk.Button(window, text="*", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click("*"))
button_times.grid(row=3, column=3, padx=3, pady=10)

button_divide = tk.Button(window, text="/", width=20, font=FONT,height=4,bg="#FFFFFF", command=lambda: click("/"))
button_divide.grid(row=4, column=3, padx=3, pady=10)

button_equals = tk.Button(window, text="=", width=20, font=FONT,height=4,bg="#FFFFFF", command=calculate)
button_equals.grid(row=4, column=2, padx=3, pady=10)

button_stop = tk.Button(window, text="delete", width=20, font=FONT,height=4,bg="#FFFFFF", command=delete)
button_stop.grid(row=4, column=0, padx=3, pady=10)

button_clear = tk.Button(window, text="clear", width=20, font=FONT,height=4,bg="#FFFFFF", command=clear)
button_clear.grid(row=5, column=0, padx=3, pady=10)

button_demical = tk.Button(window, text=".", width=20, font=FONT,height=4,bg="#FFFFFF", command=decimal)
button_demical.grid(row=5, column=1, padx=3, pady=10)

button_power = tk.Button(window, text="xʸ", width=20, height=4,bg="#FFFFFF", command=power)
button_power.grid(row=5, column=2, padx=5, pady=10)



window.mainloop()