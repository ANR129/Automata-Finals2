import tkinter as tk
from tkinter import ttk, messagebox

from login import show_login
from dashboard import show_dashboard
from patients import show_patients
from appointments import show_appointments
from medical_records import show_medical_records


class PatientManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Patient Management System")
        self.root.geometry("1100x700")
        self.root.minsize(950, 600)
        self.root.configure(bg="#f3f6fb")

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("Treeview", rowheight=28, font=("Segoe UI", 9))
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        style.configure("TButton", font=("Segoe UI", 9), padding=6)

        self.content = None
        show_login(self)

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_dashboard(self):
        show_dashboard(self)

    def show_patients(self):
        show_patients(self)

    def show_appointments(self):
        show_appointments(self)

    def show_medical_records(self):
        show_medical_records(self)

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to log out?"):
            show_login(self)


if __name__ == "__main__":
    root = tk.Tk()
    app = PatientManagementSystem(root)
    root.mainloop()
