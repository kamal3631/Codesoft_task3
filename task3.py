import random
import string
import tkinter as tk
from tkinter import messagebox


def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            messagebox.showerror("Error", "Length must be greater than 0")
            return

        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))

        result_entry.delete(0, tk.END)
        result_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")


root = tk.Tk()
root.title("Password Generator")
root.geometry("350x200")
root.resizable(False, False)


tk.Label(root, text="Password Generator", font=("Arial", 14, "bold")).pack(pady=5)
tk.Label(root, text="Enter Password Length:").pack()


length_entry = tk.Entry(root)
length_entry.pack(pady=5)


tk.Button(root, text="Generate Password", command=generate_password).pack(pady=5)


result_entry = tk.Entry(root, width=30)
result_entry.pack(pady=5)


root.mainloop()