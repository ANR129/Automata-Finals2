import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import data_store as store
from patients import _build_shell


def show_medical_records(app):
    app.clear_window()
    _build_shell(app, "Medical Records")

    toolbar = tk.Frame(app.content, bg="#f3f6fb")
    toolbar.pack(fill="x", pady=(0, 12))

    ttk.Button(toolbar, text="Add Medical Record",
               command=lambda: record_form(app, refresh)).pack(side="left")
    ttk.Button(toolbar, text="Delete Selected",
               command=lambda: delete_record(tree, refresh)).pack(side="left", padx=7)

    panel = tk.Frame(app.content, bg="white", padx=12, pady=12,
                     highlightbackground="#e1e7ef", highlightthickness=1)
    panel.pack(fill="both", expand=True)

    columns = ("Record ID", "Patient", "Date", "Doctor", "Notes")
    tree = ttk.Treeview(panel, columns=columns, show="headings")
    for col, width in zip(columns, (100, 180, 120, 160, 400)):
        tree.heading(col, text=col)
        tree.column(col, width=width)
    tree.pack(fill="both", expand=True)

    def refresh():
        tree.delete(*tree.get_children())
        for record in store.medical_records:
            tree.insert("", "end", values=(
                record["id"], record["patient"], record["date"],
                record["doctor"], record["notes"]
            ))

    refresh()


def record_form(app, refresh):
    if not store.patients:
        messagebox.showwarning("No Patients", "Register a patient first.")
        return

    win = tk.Toplevel(app.root)
    win.title("Add Medical Record")
    win.geometry("460x430")
    win.transient(app.root)
    win.grab_set()

    tk.Label(win, text="Add Medical Record", font=("Segoe UI", 15, "bold"),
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

    tk.Label(form, text="Doctor").pack(anchor="w")
    doctor = ttk.Entry(form)
    doctor.pack(fill="x", pady=(3, 10), ipady=4)

    tk.Label(form, text="Medical Notes").pack(anchor="w")
    notes = tk.Text(form, height=7, wrap="word", font=("Segoe UI", 9))
    notes.pack(fill="both", expand=True, pady=(3, 8))

    def save():
        try:
            patient_id = int(patient_var.get().split(" - ")[0])
        except (ValueError, IndexError):
            messagebox.showerror("Missing Patient", "Select a patient.", parent=win)
            return

        doctor_name = doctor.get().strip()
        note_text = notes.get("1.0", "end").strip()
        if not doctor_name or not note_text:
            messagebox.showerror("Missing Information",
                                 "Enter the doctor and medical notes.", parent=win)
            return

        patient = next(p for p in store.patients if p["id"] == patient_id)
        store.medical_records.append({
            "id": store.next_record_id,
            "patient": patient["name"],
            "patient_id": patient_id,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "doctor": doctor_name,
            "notes": note_text
        })
        store.next_record_id += 1
        win.destroy()
        refresh()
        messagebox.showinfo("Success", "Medical record added successfully.")

    ttk.Button(win, text="Save Record", command=save).pack(
        fill="x", padx=22, pady=15
    )


def delete_record(tree, refresh):
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select Record", "Select a medical record first.")
        return

    record_id = int(tree.item(selected[0], "values")[0])
    record = next((r for r in store.medical_records if r["id"] == record_id), None)

    if record and messagebox.askyesno("Confirm Delete", "Delete this medical record?"):
        store.medical_records.remove(record)
        refresh()
