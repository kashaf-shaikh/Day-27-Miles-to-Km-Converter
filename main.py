# from tkinter import *

# window = Tk()
# window.title(string="Mile to Km Convertor")
# # window.geometry("450x250")
# window.config(padx=20, pady=20)

# #Entry box:
# my_entry = Entry(
#     font=("Arial", 14),
#     width=10,
#     justify="center",
#     bd=2,
#     relief="solid",
#     bg="white",
#     fg="red",
#     insertbackground="red"
# )
# my_entry.insert(END, string="0")
# my_entry.grid(row=0,column=1,padx=10,pady=10)

# #Label
# my_label = Label(text="Miles",font=("courier",15,"bold"),fg="blue")
# my_label.grid(row=0,column=2,padx=10,pady=10)

# #is equal to Label:
# is_equal_to = Label(text="is equal to",font=("courier",15,"bold"))
# is_equal_to.grid(row=1,column=0,padx=10,pady=10)


# #  0 label.
# answer_label = Label(text="0",font=("courier",15,"bold"))
# answer_label.grid(row=1,column=1,padx=10,pady=10)

# #Km label.
# km_label = Label(text="Km",font=("courier",15,"bold"))
# km_label.grid(row=1,column=2,padx=10,pady=10)

# def miles_to_kilometer():
#     miles = int(my_entry.get())
#     kilometer = round(miles * 1.6,)
#     answer_label.config(text=kilometer)

# # button to calculate.
# button = Button(text="Calculate",command=miles_to_kilometer,  font=("Arial",15,"bold"))
# button.grid(row=2,column=1,padx=10,pady=10)


# window.mainloop()

from tkinter import *

window = Tk()
window.title("Miles to Km Converter")
window.config(bg="light gray", padx=30, pady=30)

# ---------------- Entry ---------------- #
my_entry = Entry(
    font=("Arial", 16, "bold"),
    width=10,
    justify="center",
    bd=2,
    relief="solid",
    bg="white",
    fg="blue",
    insertbackground="blue"
)
my_entry.insert(END, "0")
my_entry.grid(row=0, column=1, padx=10, pady=10)

# ---------------- Miles Label ---------------- #
my_label = Label(
    text="Miles",
    font=("Arial", 16, "bold"),
    bg="light gray",
    fg="navy"
)
my_label.grid(row=0, column=2, padx=10, pady=10)

# ---------------- Is Equal To ---------------- #
is_equal_to = Label(
    text="is equal to",
    font=("Arial", 16),
    bg="light gray",
    fg="black"
)
is_equal_to.grid(row=1, column=0, padx=10, pady=10)

# ---------------- Answer ---------------- #
answer_label = Label(
    text="0",
    font=("Arial", 16, "bold"),
    bg="light gray",
    fg="green"
)
answer_label.grid(row=1, column=1, padx=10, pady=10)

# ---------------- Km Label ---------------- #
km_label = Label(
    text="Km",
    font=("Arial", 16, "bold"),
    bg="light gray",
    fg="navy"
)
km_label.grid(row=1, column=2, padx=10, pady=10)

# ---------------- Function ---------------- #
def miles_to_kilometer():
    miles = float(my_entry.get())
    kilometer = round(miles * 1.609, 2)
    answer_label.config(text=kilometer)

# ---------------- Button ---------------- #
button = Button(
    text="Calculate",
    command=miles_to_kilometer,
    font=("Arial", 14, "bold"),
    bg="blue",
    fg="white",
    activebackground="navy",
    activeforeground="white",
    relief="raised",
    bd=2,
    padx=10,
    pady=5,
    cursor="hand2"
)
button.grid(row=2, column=1, pady=20)

window.mainloop()
# from tkinter import *

# window = Tk()

# frame = Frame(bg="red", padx=2, pady=2)
# frame.pack()

# entry = Entry(frame)
# entry.pack()

# window.mainloop()