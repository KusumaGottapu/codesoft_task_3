
import tkinter as tk
from tkinter import messagebox
import string
import secrets

def generate_password():
    try:
        length = int(length_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid password length!")
        return

    if length < 4 or length > 128:
        messagebox.showerror("Error", "Length must be between 4 and 128!")
        return

    characters = ""
    password = []

    if upper_var.get():
        characters += string.ascii_uppercase
        password.append(secrets.choice(string.ascii_uppercase))

    if lower_var.get():
        characters += string.ascii_lowercase
        password.append(secrets.choice(string.ascii_lowercase))

    if digit_var.get():
        characters += string.digits
        password.append(secrets.choice(string.digits))

    if symbol_var.get():
        characters += string.punctuation
        password.append(secrets.choice(string.punctuation))

    if not characters:
        messagebox.showwarning("Warning", "Select at least one character type!")
        return

    if length < len(password):
        messagebox.showwarning(
            "Warning", "Length is too short for selected character types!"
        )
        return

    while len(password) < length:
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)
    final_password = ''.join(password)

    password_entry.config(state="normal")
    password_entry.delete(0, tk.END)
    password_entry.insert(0, final_password)
    password_entry.config(state="readonly")

    update_strength(length)


def update_strength(length):
    selected = sum([
        upper_var.get(),
        lower_var.get(),
        digit_var.get(),
        symbol_var.get()
    ])

    if length >= 16 and selected >= 3:
        strength_label.config(text="Strength: Strong 💪", fg="#4ade80")
    elif length >= 10 and selected >= 2:
        strength_label.config(text="Strength: Medium ⚡", fg="#facc15")
    else:
        strength_label.config(text="Strength: Weak ⚠", fg="#f87171")


def copy_password():
    password = password_entry.get()

    if not password:
        messagebox.showwarning("Warning", "Generate a password first!")
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()

    messagebox.showinfo("Copied", "Password copied to clipboard!")


def reset_fields():
    length_entry.delete(0, tk.END)
    length_entry.insert(0, "12")

    upper_var.set(True)
    lower_var.set(True)
    digit_var.set(True)
    symbol_var.set(True)

    password_entry.config(state="normal")
    password_entry.delete(0, tk.END)
    password_entry.config(state="readonly")

    strength_label.config(text="Strength: --", fg="#cbd5e1")


root = tk.Tk()
root.title("Secure Password Generator")
root.geometry("500x600")
root.resizable(False, False)
root.configure(bg="#0f172a")

# Title
title = tk.Label(
    root,
    text="🔐 PASSWORD GENERATOR",
    font=("Arial", 20, "bold"),
    bg="#0f172a",
    fg="#38bdf8"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Create a strong and secure password",
    font=("Arial", 11),
    bg="#0f172a",
    fg="#cbd5e1"
)
subtitle.pack(pady=5)

# Password length
length_label = tk.Label(
    root, text="Password Length:",
    font=("Arial", 12, "bold"),
    bg="#0f172a", fg="white"
)
length_label.pack(pady=(20, 5))

length_entry = tk.Entry(
    root, font=("Arial", 14),
    justify="center", width=10
)
length_entry.insert(0, "12")
length_entry.pack(pady=5)

# Character options
options_frame = tk.Frame(root, bg="#1e293b")
options_frame.pack(pady=15, padx=30, fill="x")

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digit_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

options = [
    ("Uppercase letters (A-Z)", upper_var),
    ("Lowercase letters (a-z)", lower_var),
    ("Numbers (0-9)", digit_var),
    ("Special symbols (!@#)", symbol_var)
]

for text, variable in options:
    checkbox = tk.Checkbutton(
        options_frame,
        text=text,
        variable=variable,
        font=("Arial", 11),
        bg="#1e293b",
        fg="white",
        activebackground="#1e293b",
        activeforeground="white",
        selectcolor="#334155",
        anchor="w"
    )
    checkbox.pack(pady=8, padx=15, anchor="w")

# Generate button
generate_button = tk.Button(
    root, text="⚡ Generate Password",
    command=generate_password,
    font=("Arial", 12, "bold"),
    bg="#2563eb", fg="white",
    activebackground="#1d4ed8",
    width=25, pady=8, cursor="hand2"
)
generate_button.pack(pady=15)

# Password output
password_entry = tk.Entry(
    root, font=("Arial", 14, "bold"),
    justify="center", width=32,
    state="readonly",
    readonlybackground="#334155",
    fg="#4ade80"
)
password_entry.pack(pady=10)

# Strength indicator
strength_label = tk.Label(
    root, text="Strength: --",
    font=("Arial", 12, "bold"),
    bg="#0f172a", fg="#cbd5e1"
)
strength_label.pack(pady=5)

# Copy button
copy_button = tk.Button(
    root, text="📋 Copy Password",
    command=copy_password,
    font=("Arial", 11, "bold"),
    bg="#059669", fg="white",
    width=20, pady=6, cursor="hand2"
)
copy_button.pack(pady=10)

# Reset button
reset_button = tk.Button(
    root, text="🔄 Reset",
    command=reset_fields,
    font=("Arial", 11),
    bg="#475569", fg="white",
    width=20, pady=6, cursor="hand2"
)
reset_button.pack(pady=5)

footer = tk.Label(
    root,
    text="Stay safe. Use unique passwords!",
    font=("Arial", 10, "italic"),
    bg="#0f172a", fg="#94a3b8"
)
footer.pack(side="bottom", pady=15)

root.mainloop()
