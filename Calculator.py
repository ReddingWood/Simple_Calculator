from tkinter import *

#Evaluate expression and handle errors
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, END)
        entry.insert(END, str(result))
    except Exception:
        entry.delete(0, END)
        entry.insert(END, "Error")

# Append value to entry field  
def append_value(value):
    entry.insert(END, value)

#Clear the entry field
def clear():
    entry.delete(0, END)

root = Tk()
root.title("Simple Calculator")

#Entry field for input and output
entry = Entry(root, width=30, borderwidth=20, font=('Arial', 30), relief=SUNKEN)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

#Button creation and placement
buttons = [
    ('+', 1, 3),
    ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
    ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('*', 3, 3),
    ('7', 4, 0), ('8', 4, 1), ('9', 4, 2), ('/', 4, 3),
    ('0', 5, 0), ('=', 5, 1)
]

# Create buttons and assign functions
for (text, row, col) in buttons:
    if text == "=":
        Button(root, text=text, padx=70, pady=30, font=('Arial', 14), command=calculate).grid(row=row, column=col, columnspan=3, sticky='we')
    else:
        Button(root, text=text, padx=70, pady=30, font=('Arial', 14), command=lambda t=text: append_value(t)).grid(row=row, column=col)

#Clear button
Button(root, text='Clear', padx=70, pady=30, font=('Arial', 14), command=clear).grid(row=1, column=0, columnspan=3, sticky='we')


root.mainloop()