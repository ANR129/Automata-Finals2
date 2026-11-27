import tkinter as tk
from tkinter import ttk
import data_store as store


def show_dashboard(app):
    app.clear_window()

    header = tk.Frame(app.root, bg="#17365d", height=66)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header, text="Patient Management System",
        bg="#17365d", fg="white", font=("Segoe UI", 17, "bold")
    ).pack(side="left", padx=22, pady=15)

    ttk.Button(header, text="Logout", command=app.logout).pack(
        side="right", padx=20, pady=15
    )

    body = tk.Frame(app.root, bg="#f3f6fb")
    body.pack(fill="both", expand=True)

    sidebar = tk.Frame(
        body, bg="white", width=205,
        highlightbackground="#e1e7ef", highlightthickness=1
    )
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    tk.Label(
        sidebar, text="MAIN MENU", bg="white", fg="#667085",
        font=("Segoe UI", 9, "bold")
    ).pack(anchor="w", padx=18, pady=(22, 12))

    menu = [
        ("Dashboard", app.show_dashboard),
        ("Patient Management", app.show_patients),
        ("Appointments", app.show_appointments),
        ("Medical Records", app.show_medical_records),
    ]

    for label, command in menu:
        ttk.Button(sidebar, text=label, command=command).pack(
            fill="x", padx=12, pady=5
        )

    app.content = tk.Frame(body, bg="#f3f6fb", padx=25, pady=22)
    app.content.pack(side="left", fill="both", expand=True)

    tk.Label(
        app.content, text="Dashboard", bg="#f3f6fb",
        fg="#17365d", font=("Segoe UI", 19, "bold")
    ).pack(anchor="w")

    tk.Label(
        app.content, text="Overview of clinic activity.",
        bg="#f3f6fb", fg="#667085"
    ).pack(anchor="w", pady=(3, 16))

    stats = tk.Frame(app.content, bg="#f3f6fb")
    stats.pack(fill="x", pady=8)

    cards = [
        ("Registered Patients", len(store.patients)),
        ("Appointments", len(store.appointments)),
        ("Medical Records", len(store.medical_records)),
    ]

    for title, value in cards:
        card = tk.Frame(
            stats, bg="white", padx=20, pady=18,
            highlightbackground="#e1e7ef", highlightthickness=1
        )
        card.pack(side="left", fill="x", expand=True, padx=(0, 12))

        tk.Label(card, text=title, bg="white", fg="#667085").pack(anchor="w")
        tk.Label(
            card, text=str(value), bg="white", fg="#17365d",
            font=("Segoe UI", 24, "bold")
        ).pack(anchor="w", pady=(7, 0))

    recent = tk.Frame(
        app.content, bg="white", padx=16, pady=14,
        highlightbackground="#e1e7ef", highlightthickness=1
    )
    recent.pack(fill="both", expand=True, pady=(18, 0))

    tk.Label(
        recent, text="Recent Appointments", bg="white",
        fg="#17365d", font=("Segoe UI", 12, "bold")
    ).pack(anchor="w", pady=(0, 10))

    columns = ("ID", "Patient", "Doctor", "Date", "Time", "Status")
    tree = ttk.Treeview(recent, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120)

    tree.pack(fill="both", expand=True)

    for item in reversed(store.appointments[-8:]):
        tree.insert("", "end", values=(
            item["id"], item["patient"], item["doctor"],
            item["date"], item["time"], item["status"]
        ))
