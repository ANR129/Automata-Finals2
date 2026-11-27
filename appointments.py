import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import data_store as store
from patients import _build_shell


def show_appointments(app):
    app.clear_window()
    _build_shell(app, "Appointment Management")

    toolbar = tk.Frame(app.content, bg="#f3f6fb")
    toolbar.pack(fill="x", pady=(0, 12))

    ttk.Button(toolbar, text="Book Appointment",
               command=lambda: appointment_form(app, refresh)).pack(side="left")
    ttk.Button(toolbar, text="Update Status",
               command=lambda: update_status(tree, refresh)).pack(side="left", padx=7)
    ttk.Button(toolbar, text="Delete Selected",
               command=lambda: delete_appointment(tree, refresh)).pack(side="left")

    panel = tk.Frame(app.content, bg="white", padx=12, pady=12,
                     highlightbackground="#e1e7ef", highlightthickness=1)
    panel.pack(fill="both", expand=True)

    columns = ("Appointment ID", "Patient", "Doctor", "Date", "Time", "Status")
    tree = ttk.Treeview(panel, columns=columns, show="headings")
    for col, width in zip(columns, (110, 180, 170, 120, 100, 120)):
        tree.heading(col, text=col)
        tree.column(col, width=width)
    tree.pack(fill="both", expand=True)

    def refresh():
        tree.delete(*tree.get_children())
        for item in store.appointments:
            tree.insert("", "end", values=(
                item["id"], item["patient"], item["doctor"],
                item["date"], item["time"], item["status"]
            ))

    refresh()


def appointment_form(app, refresh):
    if not store.patients:
        messagebox.showwarning("No Patients", "Register a patient before booking.")
        return

    win = tk.Toplevel(app.root)
    win.title("Book Appointment")
    win.geometry("420x390")
    win.transient(app.root)
    win.grab_set()

    tk.Label(win, text="Book Appointment", font=("Segoe UI", 15, "bold"),
             fg="#17365d").pack(anchor="w", padx=22, pady=(20, 12))
    form = tk.Frame(win, padx=22)
    form.pack(fill="both", expand=True)

    tk.Label(form, text="Patient").pack(anchor="w")
    patient_var = tk.StringVar()
    patient_box = ttk.Combobox(
        form, textvariable=patient_var, state="readonly",
        values=[f'{p["id"]} - {p["name"]}' for p in store.patients]
    )
    patient_box.pack(fill="x", pady=(3, 10), ipady=4)

    tk.Label(form, text="Assigned Doctor").pack(anchor="w")
    doctor = ttk.Entry(form)
    doctor.pack(fill="x", pady=(3, 10), ipady=4)

    tk.Label(form, text="Date (YYYY-MM-DD)").pack(anchor="w")
    date = ttk.Entry(form)
    date.insert(0, datetime.now().strftime("%Y-%m-%d"))
    date.pack(fill="x", pady=(3, 10), ipady=4)

    tk.Label(form, text="Time (HH:MM)").pack(anchor="w")
    time = ttk.Entry(form)
    time.insert(0, "09:00")
    time.pack(fill="x", pady=(3, 10), ipady=4)

    def save():
        try:
            patient_id = int(patient_var.get().split(" - ")[0])
            datetime.strptime(date.get().strip(), "%Y-%m-%d")
            datetime.strptime(time.get().strip(), "%H:%M")
        except (ValueError, IndexError):
            messagebox.showerror("Invalid Input",
                                 "Select a patient and enter a valid date and time.", parent=win)
            return

        if not doctor.get().strip():
            messagebox.showerror("Missing Doctor", "Enter the doctor's name.", parent=win)
            return

        patient = next(p for p in store.patients if p["id"] == patient_id)
        store.appointments.append({
            "id": store.next_appointment_id,
            "patient": patient["name"],
            "patient_id": patient_id,
            "doctor": doctor.get().strip(),
            "date": date.get().strip(),
            "time": time.get().strip(),
            "status": "Scheduled"
        })
        store.next_appointment_id += 1
        win.destroy()
        refresh()
        messagebox.showinfo("Success", "Appointment booked successfully.")

    ttk.Button(win, text="Save Appointment", command=save).pack(
        fill="x", padx=22, pady=16
    )


def _selected_appointment(tree):
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select Appointment", "Select an appointment first.")
        return None
    appointment_id = int(tree.item(selected[0], "values")[0])
    return next((a for a in store.appointments if a["id"] == appointment_id), None)


def update_status(tree, refresh):
    appointment = _selected_appointment(tree)
    if not appointment:
        return

    win = tk.Toplevel(tree)
    win.title("Update Status")
    win.geometry("300x170")
    win.transient(tree)
    win.grab_set()

    tk.Label(win, text="Select appointment status").pack(pady=(20, 8))
    status = tk.StringVar(value=appointment["status"])
    ttk.Combobox(win, textvariable=status, state="readonly",
                 values=["Scheduled", "Completed", "Cancelled"]).pack(fill="x", padx=22)

    def save():
        appointment["status"] = status.get()
        win.destroy()
        refresh()

    ttk.Button(win, text="Update", command=save).pack(pady=16)


def delete_appointment(tree, refresh):
    appointment = _selected_appointment(tree)
    if appointment and messagebox.askyesno("Confirm Delete", "Delete this appointment?"):
        store.appointments.remove(appointment)
        refresh()
