import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import data_store as store


def show_patients(app):
    app.clear_window()
    _build_shell(app, "Patient Management")

    toolbar = tk.Frame(app.content, bg="#f3f6fb")
    toolbar.pack(fill="x", pady=(0, 12))

    ttk.Button(toolbar, text="Add New Patient",
               command=lambda: patient_form(app, refresh)).pack(side="left")
    ttk.Button(toolbar, text="Edit Selected",
               command=lambda: edit_selected(app, tree, refresh)).pack(side="left", padx=7)
    ttk.Button(toolbar, text="Delete Selected",
               command=lambda: delete_selected(tree, refresh)).pack(side="left")

    search_frame = tk.Frame(toolbar, bg="#f3f6fb")
    search_frame.pack(side="right")
    tk.Label(search_frame, text="Search:", bg="#f3f6fb").pack(side="left", padx=6)
    search = ttk.Entry(search_frame, width=25)
    search.pack(side="left")

    panel = tk.Frame(
        app.content, bg="white", padx=12, pady=12,
        highlightbackground="#e1e7ef", highlightthickness=1
    )
    panel.pack(fill="both", expand=True)

    columns = ("Patient ID", "Full Name", "Date of Birth", "Gender",
               "Contact Number", "Address")
    tree = ttk.Treeview(panel, columns=columns, show="headings")
    widths = (90, 180, 110, 90, 130, 250)
    for col, width in zip(columns, widths):
        tree.heading(col, text=col)
        tree.column(col, width=width, minwidth=65)

    tree.pack(fill="both", expand=True)

    def refresh(*args):
        tree.delete(*tree.get_children())
        query = search.get().strip().lower()
        for patient in store.patients:
            if query and query not in " ".join(map(str, patient.values())).lower():
                continue
            tree.insert("", "end", values=(
                patient["id"], patient["name"], patient["dob"],
                patient["gender"], patient["contact"], patient["address"]
            ))

    search.bind("<KeyRelease>", refresh)
    refresh()


def _build_shell(app, title):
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

    sidebar = tk.Frame(body, bg="white", width=205)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    tk.Label(sidebar, text="MAIN MENU", bg="white", fg="#667085",
             font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=18, pady=(22, 12))

    for label, command in [
        ("Dashboard", app.show_dashboard),
        ("Patient Management", app.show_patients),
        ("Appointments", app.show_appointments),
        ("Medical Records", app.show_medical_records),
    ]:
        ttk.Button(sidebar, text=label, command=command).pack(
            fill="x", padx=12, pady=5
        )

    app.content = tk.Frame(body, bg="#f3f6fb", padx=25, pady=22)
    app.content.pack(side="left", fill="both", expand=True)

    tk.Label(app.content, text=title, bg="#f3f6fb", fg="#17365d",
             font=("Segoe UI", 19, "bold")).pack(anchor="w")
    tk.Label(app.content, text="Register, search, update, and manage patient information.",
             bg="#f3f6fb", fg="#667085").pack(anchor="w", pady=(3, 16))


def patient_form(app, refresh, patient=None):
    editing = patient is not None
    win = tk.Toplevel(app.root)
    win.title("Edit Patient" if editing else "Add New Patient")
    win.geometry("440x540")
    win.transient(app.root)
    win.grab_set()

    tk.Label(win, text="Patient Information", font=("Segoe UI", 15, "bold"),
             fg="#17365d").pack(anchor="w", padx=22, pady=(20, 15))

    form = tk.Frame(win, padx=22)
    form.pack(fill="both", expand=True)

    fields = [
        ("Full Name", "name"),
        ("Date of Birth (YYYY-MM-DD)", "dob"),
        ("Gender", "gender"),
        ("Contact Number", "contact"),
        ("Address", "address"),
        ("Emergency Contact", "emergency"),
    ]
    entries = {}

    for label, key in fields:
        tk.Label(form, text=label).pack(anchor="w", pady=(5, 2))
        if key == "gender":
            widget = ttk.Combobox(form, values=["Female", "Male", "Other"],
                                  state="readonly")
        else:
            widget = ttk.Entry(form)
        widget.pack(fill="x", ipady=4, pady=(0, 5))
        if editing:
            widget.insert(0, patient.get(key, ""))
        entries[key] = widget

    def save():
        data = {key: widget.get().strip() for key, widget in entries.items()}
        if not all(data[k] for k in ("name", "dob", "gender", "contact")):
            messagebox.showerror("Missing Information",
                                 "Complete name, date of birth, gender, and contact.", parent=win)
            return
        try:
            datetime.strptime(data["dob"], "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Invalid Date", "Use YYYY-MM-DD for date of birth.", parent=win)
            return

        if editing:
            patient.update(data)
        else:
            data["id"] = store.next_patient_id
            store.next_patient_id += 1
            store.patients.append(data)

        win.destroy()
        refresh()
        messagebox.showinfo("Success", "Patient information saved.")

    ttk.Button(win, text="Save Patient", command=save).pack(
        fill="x", padx=22, pady=18
    )


def _selected_patient(tree):
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select Patient", "Please select a patient.")
        return None
    patient_id = int(tree.item(selected[0], "values")[0])
    return next((p for p in store.patients if p["id"] == patient_id), None)


def edit_selected(app, tree, refresh):
    patient = _selected_patient(tree)
    if patient:
        patient_form(app, refresh, patient)


def delete_selected(tree, refresh):
    patient = _selected_patient(tree)
    if patient and messagebox.askyesno("Confirm Delete", f"Delete {patient['name']}?"):
        store.patients.remove(patient)
        refresh()
