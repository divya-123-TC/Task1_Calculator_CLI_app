# Task1_Calculator_CLI_app


A lightweight and secure Command-Line Calculator developed in Python.
This application enables users to compute arithmetic expressions directly from the terminal, designed with safe expression evaluation using Python’s ast module.

 Overview

This project demonstrates a simple yet practical CLI tool built using core Python concepts.
It supports essential mathematical operations and features an interactive REPL environment for real-time user input.

 Features

Safe expression evaluation (no eval() used)

Supports:

Addition (+)

Subtraction (-)

Multiplication (*)

Division (/)

Floor Division (//)

Modulus (%)

Exponentiation ()


Interactive REPL Mode

help – list available commands

history – view previous calculations

clear – reset history

exit / quit – close the calculator


Handles invalid syntax and division errors gracefully

Accepts one-line expressions via command-line arguments



 Technologies Used

Python 3.x

VS Code / Terminal

No external libraries required





▶ How to Run

1️⃣ Start Interactive Mode

python calculator.py

You will see:

Calculator CLI — type 'help' for commands. Ctrl-D or 'exit' to quit.
calc>

2️⃣ Evaluate a Single Expression

python calculator.py "10 + 5 * 2"

Output:

20


---
 Sample Usage

calc> 5 + 3
8

calc> (10 - 2) * 4
32

calc> 15 / 3
5.0


---

🎯 Learning Outcomes

By completing this task, the following concepts are practiced:

Building command-line applications

Using Python’s ast module for safe evaluation

Implementing loops, functions, and error handling

Working with VS Code, terminal commands, and user input
