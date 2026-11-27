import tkinter as tk
from tkinter import ttk, messagebox


def show_login(app):
    app.clear_window()

    outer = tk.Frame(app.root, bg="#eaf0f8")
    outer.pack(fill="both", expand=True)

    card = tk.Frame(
        outer, bg="white", padx=42, pady=36,
        highlightbackground="#d8e1ee", highlightthickness=1
    )
    card.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(
        card, text="PATIENT MANAGEMENT SYSTEM",
        font=("Segoe UI", 18, "bold"), bg="white", fg="#17365d"
    ).pack(pady=(0, 8))

    tk.Label(
        card, text="Clinic and hospital staff portal",
        font=("Segoe UI", 10), bg="white", fg="#667085"
    ).pack(pady=(0, 24))

    tk.Label(card, text="Username", bg="white", anchor="w").pack(fill="x")
    username = ttk.Entry(card, width=34)
    username.pack(pady=(5, 14), ipady=5)

    tk.Label(card, text="Password", bg="white", anchor="w").pack(fill="x")
    password = ttk.Entry(card, width=34, show="*")
    password.pack(pady=(5, 20), ipady=5)

    def login():
        if username.get().strip() == "admin" and password.get() == "admin123":
            app.show_dashboard()
        else:
            messagebox.showerror("Login Failed", "Incorrect username or password.")

    ttk.Button(card, text="Login", command=login).pack(fill="x")
    tk.Label(
        card, text="Demo login: admin | admin123",
        bg="white", fg="#667085", font=("Segoe UI", 8)
    ).pack(pady=(16, 0))

    password.bind("<Return>", lambda event: login())
    username.focus_set()
