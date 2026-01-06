Standard Calculator (Tkinter)
Overview

This is a simple calculator built using Python Tkinter. It supports:

Basic arithmetic operations: addition (+), subtraction (-), multiplication (*), and division (/)

Decimal numbers

Keyboard input for numbers, operators, Enter (=) and C (clear)

Clean, responsive GUI using Tkinter’s grid system

Features

Mouse and keyboard input

Decimal support

Error handling for division by zero

Reusable button creation via helper function

Modern black-themed GUI

Requirements

Python 3.x

Tkinter (usually included with Python)

Optional:

calculator.ico for the window icon

How to Run

Clone or download the project folder

Open a terminal and navigate to the folder

Run the calculator:

python calculator.py


Use the mouse to click buttons or your keyboard to type numbers/operators.

Controls
Action	Input
Numbers	0-9 (keyboard or mouse)
Decimal point	. (keyboard or mouse)
Addition	+
Subtraction	-
Multiplication	*
Division	/
Equals	= or Enter
Clear	C or c
Code Structure

calculator.py – main Python file

Functions:

show_result(digit) – displays numbers on the screen

operators_control(op) – handles operator input

get_result() – calculates and shows result

clear() – clears the display

add_decimal() – handles decimal point input

key_press(event) – handles keyboard input

create_button(text, row, col, command) – helper for creating buttons