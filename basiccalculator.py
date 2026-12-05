from tkinter import *


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide}

# --- calculator state ---
current = ""            # number being typed
stored = None           # first number (after an operator is pressed)
operator = None         # pending operator
just_calculated = False # True right after pressing "="


def fmt(number):
    """Show 5.0 as 5, and trim long decimals."""
    if number == int(number):
        return str(int(number))
    return str(round(number, 10))


def show(text):
    equation_label.set(text)


def clear_all():
    global current, stored, operator, just_calculated
    current, stored, operator, just_calculated = "", None, None, False
    show("0")


def backspace():
    global current
    current = current[:-1]
    show(current if current else "0")


def button_press(char):
    """Handles digits and the decimal point."""
    global current, just_calculated
    if just_calculated:
        current = ""
        just_calculated = False
    if char == "." and "." in current:
        return
    current += str(char)
    show(current)


def operator_press(op):
    global current, stored, operator, just_calculated

    # Changing your mind about the operator (e.g. pressed + then *)
    if current == "" and stored is not None:
        operator = op
        show(f"{fmt(stored)} {op}")
        return

    if current == "":
        return

    if stored is not None and operator:
        result = OPERATIONS[operator](stored, float(current))  # chain: 2 + 3 +
        if isinstance(result, str):
            clear_all()
            show(result)
            return
        stored = result
    else:
        stored = float(current)

    operator = op
    current = ""
    just_calculated = False
    show(f"{fmt(stored)} {op}")


def equals_press():
    global current, stored, operator, just_calculated

    if stored is None or operator is None or current == "":
        return

    result = OPERATIONS[operator](stored, float(current))
    if isinstance(result, str):  # divide by zero message
        clear_all()
        show(result)
        return

    current = fmt(result)
    stored = None
    operator = None
    just_calculated = True
    show(current)


# --- window ---
window = Tk()
window.geometry("400x600")
window.title("Basic Calculator by Bunbun")
window.config(background="black")

equation_label = StringVar()
equation_label.set("0")

label = Label(window, textvariable=equation_label, font=("consolas", 20),
              bg="black", fg="white", width=20, height=4, anchor="e", padx=10)
label.pack()

frame = Frame(window, bg="black")
frame.pack()

# (text, row, column, command)
buttons = [
    ("C", 0, 0, clear_all), ("<-", 0, 1, backspace), ("/", 0, 2, lambda: operator_press("/")), ("*", 0, 3, lambda: operator_press("*")),
    (7, 1, 0, None), (8, 1, 1, None), (9, 1, 2, None), ("-", 1, 3, lambda: operator_press("-")),
    (4, 2, 0, None), (5, 2, 1, None), (6, 2, 2, None), ("+", 2, 3, lambda: operator_press("+")),
    (1, 3, 0, None), (2, 3, 1, None), (3, 3, 2, None), ("=", 3, 3, equals_press),
    (0, 4, 0, None), (".", 4, 1, None),
]

for text, row, col, cmd in buttons:
    if cmd is None:  # digit or decimal point
        cmd = lambda t=text: button_press(t)
    if text in ("+", "-", "*", "/", "="):
        colors = {"bg": "orange", "fg": "white", "activebackground": "dark orange"}
    else:
        colors = {}
    btn = Button(frame, text=text, height=3, width=7, font=("consolas", 16), command=cmd, **colors)
    btn.grid(row=row, column=col, padx=2, pady=2)

# Make "=" span two rows so it's easy to hit
frame.grid_slaves(row=3, column=3)[0].grid(rowspan=2, sticky="ns")

window.mainloop()

