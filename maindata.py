import tkinter as tk
from tkinter import *
from tkinter import messagebox

root = tk.Tk()
root.title("dupa")
root.geometry("900x900")
root.configure(bg="white")
"""
root = tk.Tk()
root.title("Text Widget Example")

text = tk.Text(root, height=8)
text.pack(padx=10, pady=10, expand=False,fill=tk.BOTH)

text.insert(
    index='1.0', 
    chars= 'This is a Text widget demo'
)
"""
tk.Label(root, text="name", bg='lightgray').grid(row=0, column=0)
tk.Label(root, text="surname", bg='lightgray').grid(row=1, column=0)

entry1 = tk.Entry(root, bg="white")
entry2 = tk.Entry(root, bg="white")

entry1.grid(row=0, column=1)
entry2.grid(row=1, column=1)

def rejestr():
    name = entry1.get()
    surname = entry2.get()
    print("Imię:", name)
    print("Nazwisko:", surname)
    #f = open("kurkuma.txt", "rt")
    #print(f.read())
    if name and surname == "":
        messagebox.showwarning("Empty", "The text box is empty.")

    

def wyczysc():
    entry1.delete(0, END)
    entry2.delete(0, END)


button1 = tk.Button(root, text="zarejestruj", command=rejestr)
button1.grid(row=2, column=0)

button2 = tk.Button(root, text="wyczysc", command=wyczysc)
button2.grid(row=2, column=1) 

def main():
    root.mainloop()

if __name__ == "__main__":
    main()