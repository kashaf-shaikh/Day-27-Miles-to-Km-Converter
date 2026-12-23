# Day 27 – Miles to Kilometers Converter

## Overview

This project is a simple desktop application built using Python's Tkinter library.

The application allows users to enter a distance in miles and convert it into kilometers by clicking the Calculate button.

It displays the converted value directly in the graphical user interface.

## Features

- Simple graphical user interface.
- Accepts distance in miles.
- Converts miles into kilometers.
- Displays the calculated result instantly.
- Uses a clickable Calculate button.
- Rounds the result to two decimal places.

## Project Structure

```text
Day-27-Miles-to-Km-Converter/
│
└── main.py
```

## How the Project Works

### 1. Creating the Main Window

```python
from tkinter import *

window = Tk()
window.title("Miles to Km Converter")
window.config(bg="light gray", padx=30, pady=30)
```

- `Tk()` creates the main application window.
- `title()` sets the window title.
- `config()` customizes the background color and padding.

### 2. Entry Widget

```python
my_entry = Entry(
    font=("Arial", 16, "bold"),
    width=10,
    justify="center"
)
```

The `Entry` widget allows users to enter the distance in miles.

The program uses:

```python
my_entry.insert(END, "0")
```

This inserts the default value `0` into the input field.

The `grid()` method positions the Entry widget inside the window.

### 3. Label Widgets

The application uses Label widgets to display:

- Miles
- Is equal to
- Converted result
- Km

Labels help organize the information and make the application easier to understand.

### 4. Miles to Kilometers Conversion

```python
def miles_to_kilometer():
    miles = float(my_entry.get())
    kilometer = round(miles * 1.609, 2)
    answer_label.config(text=kilometer)
```

This function performs the actual conversion.

Step-by-step:

1. `my_entry.get()` retrieves the value entered by the user.
2. `float()` converts the input into a decimal number.
3. The value is multiplied by `1.609`.
4. `round()` rounds the result to two decimal places.
5. `answer_label.config()` updates the displayed result.

### Conversion Formula

\[
Kilometers = Miles \times 1.609
\]

Example:

```text
Miles: 10

Kilometers: 16.09
```

### 5. Button Widget

```python
button = Button(
    text="Calculate",
    command=miles_to_kilometer
)
```

The Button widget creates a clickable Calculate button.

The `command` parameter connects the button to the conversion function.

When the user clicks the button, `miles_to_kilometer()` executes.

### 6. Grid Layout

The project uses the `grid()` geometry manager to arrange widgets in rows and columns.

For example:

```python
my_entry.grid(row=0, column=1)
```

This places the Entry widget in row 0 and column 1.

### 7. Mainloop

```python
window.mainloop()
```

Keeps the application window running and waits for user interactions.

It allows the application to respond to button clicks and other GUI events.

## Python Concepts Used

- Tkinter GUI Programming
- Widgets
- Entry Widget
- Label Widget
- Button Widget
- Grid Geometry Manager
- Functions
- Button Event Handling
- Command Parameter
- Getting User Input
- Type Conversion (`float()`)
- Mathematical Operations
- Rounding Values (`round()`)
- Updating Widget Properties (`config()`)
- Main Event Loop (`mainloop()`)

## Technologies Used

- Python 3
- Tkinter
- VS Code

Tkinter is included with most standard Python installations, so a separate pip installation is generally not required.

## How to Run

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Day-27-Miles-to-Km-Converter
```

3. Run the Python file:

```bash
python main.py
```

4. Enter a distance in miles.

5. Click the Calculate button to view the result in kilometers.

## What I Learned

Through this project, I learned how to create a desktop GUI application using Python Tkinter.

I understood how to create and configure widgets, arrange them using the Grid geometry manager, retrieve user input, and update labels dynamically.

I also learned how button events work and how to connect a function to a GUI button using the `command` parameter.

---

**Day 27 of 100 Days of Code – Python Bootcamp**