import tkinter as tk
import math

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

entry = tk.Entry(root, width=16, font=('Arial', 24),
                 borderwidth=2, relief="ridge")
entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5)


def button_click(value):
    entry.insert(tk.END, value)


def clear():
    entry.delete(0, tk.END)


def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))

    except:
        entry.insert(0, tk.END)
        entry.insert(0, "Error")


def square_root():
    try:
        number = float(entry.get())
        result = math.sqrt(number)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.insert(0, tk.END)
        entry.insert(0, "Error")


def square():
    try:
        number = float(entry.get())
        result = number * number
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


buttons = [
    ('AC', clear), ('/', lambda: button_click('/')), ('*',
                                                      lambda: button_click('*')), ('-', lambda: button_click('-')),
    ('7', lambda: button_click('7')), ('8', lambda: button_click('8')
                                       ), ('9', lambda: button_click('9')), ('+', lambda: button_click('+')),
    ('4', lambda: button_click('4')), ('5', lambda: button_click(
        '5')), ('6', lambda: button_click('6')), ('=', calculate),
    ('1', lambda: button_click('1')), ('2', lambda: button_click('2')
                                       ), ('3', lambda: button_click('3')), ('.', lambda: button_click('.')),
    ('0', lambda: button_click('0')), ('√ ', square_root), ('² ', square)
]

row_val = 1
col_val = 0
for (text, cmd) in buttons:
    button = tk.Button(root, text=text, width=5, height=2, command=cmd)
    button.grid(row=row_val, column=col_val, padx=2, pady=2)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

root.mainloop()
