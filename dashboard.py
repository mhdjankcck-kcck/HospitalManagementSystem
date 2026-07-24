import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from database import connect_db
import subprocess
# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()
root.title("Hospital Management System")
root.geometry("1400x750")
root.configure(bg="#ECF0F1")
root.resizable(False, False)

# -----------------------------
# Header
# -----------------------------
header = tk.Frame(root, bg="#0B6E4F", height=70)
header.pack(fill="x")

title = tk.Label(
    header,
    text="🏥 HOSPITAL MANAGEMENT SYSTEM",
    font=("Arial", 24, "bold"),
    bg="#0B6E4F",
    fg="white"
)
title.pack(side="left", padx=30, pady=15)

# -----------------------------
# Live Date & Time
# -----------------------------
time_label = tk.Label(
    header,
    font=("Arial", 12, "bold"),
    bg="#0B6E4F",
    fg="white"
)
time_label.pack(side="right", padx=20)

def update_time():
    now = datetime.now()
    current = now.strftime("%d-%m-%Y  %I:%M:%S %p")
    time_label.config(text=current)
    root.after(1000, update_time)

update_time()

# -----------------------------
# Sidebar
# -----------------------------
sidebar = tk.Frame(root, bg="#145A32", width=240)
sidebar.pack(side="left", fill="y")

menu = tk.Label(
    sidebar,
    text="MENU",
    font=("Arial", 20, "bold"),
    bg="#145A32",
    fg="white"
)
menu.pack(pady=20)

# -----------------------------
# Button Function
# -----------------------------
# -----------------------------
# Open Modules
# -----------------------------

def open_module(module):

    if module == "Patients":
        subprocess.Popen(["python", "patient.py"])

    elif module == "Doctors":
        subprocess.Popen(["python", "doctor.py"])

    elif module == "Appointment":
        subprocess.Popen(["python", "appointment.py"])

    elif module == "Billing":
        subprocess.Popen(["python", "billing.py"])
    elif module == "Reports":
        subprocess.Popen(["python", "reports.py"])
    

# -----------------------------
# Sidebar Buttons
# -----------------------------
button_names = [
    "🏠 Dashboard",
    "👤 Patients",
    "👨‍⚕️ Doctors",
    "📅 Appointment",
    "💳 Billing",
    "📊 Reports",
    "🚪 Logout"
]

for name in button_names:

    btn = tk.Button(
        sidebar,
        text=name,
        font=("Arial", 12, "bold"),
        bg="#1E8449",
        fg="white",
        width=22,
        height=2,
        relief="flat",
        cursor="hand2",
        command=lambda n=name: open_module(n.split(" ",1)[1])
    )

    btn.pack(pady=6)

# -----------------------------
# Main Content Area
# -----------------------------
content = tk.Frame(root, bg="#ECF0F1")
content.pack(side="left", fill="both", expand=True)

welcome = tk.Label(
    content,
    text="Welcome Admin 👋",
    font=("Arial", 28, "bold"),
    bg="#ECF0F1",
    fg="#145A32"
)
# -----------------------------
# Get Dashboard Data
# -----------------------------

def get_dashboard_data():

    conn = connect_db()

    if conn is None:
        return 0,0,0,0

    cursor = conn.cursor()

    try:

        cursor.execute("SELECT COUNT(*) FROM patients")
        patients = cursor.fetchone()[0]


        cursor.execute("SELECT COUNT(*) FROM doctors")
        doctors = cursor.fetchone()[0]


        cursor.execute("SELECT COUNT(*) FROM appointments")
        appointments = cursor.fetchone()[0]


        cursor.execute("SELECT SUM(total_amount) FROM bills")
        revenue = cursor.fetchone()[0]


        if revenue is None:
            revenue = 0


        return patients, doctors, appointments, revenue


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )

        return 0,0,0,0


    finally:

        cursor.close()
        conn.close()
welcome.pack(pady=25)# -----------------------------
# Dashboard Cards
# -----------------------------

cards_frame = tk.Frame(content, bg="#ECF0F1")
cards_frame.pack(pady=30)

patients, doctors, appointments, revenue = get_dashboard_data()


card_details = [
    ("👤", "Total Patients", str(patients)),
    ("👨‍⚕️", "Doctors", str(doctors)),
    ("📅", "Appointments", str(appointments)),
    ("💰", "Revenue", "₹" + str(revenue))
]

row = 0
col = 0

for icon, title, value in card_details:

    card = tk.Frame(
        cards_frame,
        bg="white",
        width=260,
        height=150,
        bd=2,
        relief="ridge"
    )

    card.grid(row=row, column=col, padx=20, pady=20)
    card.pack_propagate(False)

    tk.Label(
        card,
        text=icon,
        font=("Arial",30),
        bg="white"
    ).pack(pady=8)

    tk.Label(
        card,
        text=title,
        font=("Arial",14,"bold"),
        bg="white",
        fg="#145A32"
    ).pack()

    tk.Label(
        card,
        text=value,
        font=("Arial",22,"bold"),
        bg="white",
        fg="#2C3E50"
    ).pack(pady=5)

    col += 1

    if col == 2:
        col = 0
        row += 1

# -----------------------------
# Bottom Welcome Box
# -----------------------------

info_box = tk.Frame(
    content,
    bg="white",
    width=650,
    height=140,
    bd=2,
    relief="ridge"
)

info_box.pack(pady=20)
info_box.pack_propagate(False)

tk.Label(
    info_box,
    text="🏥 Welcome to Hospital Management System",
    font=("Arial",18,"bold"),
    bg="white",
    fg="#145A32"
).pack(pady=15)

tk.Label(
    info_box,
    text="Manage Patients, Doctors, Appointments, Billing and Reports\nusing the sidebar menu.",
    font=("Arial",12),
    bg="white"
).pack()# -----------------------------
# Logout Function
# -----------------------------

def logout():

    answer = messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    )

    if answer:
        root.destroy()


# -----------------------------
# Connect Logout Button
# -----------------------------

for widget in sidebar.winfo_children():

    if isinstance(widget, tk.Button):

        if widget["text"] == "🚪 Logout":

            widget.config(command=logout)


# -----------------------------
# Footer
# -----------------------------

footer = tk.Frame(root, bg="#0B6E4F", height=30)
footer.pack(side="bottom", fill="x")

footer_label = tk.Label(
    footer,
    text="Hospital Management System | Developed using Python Tkinter + MySQL",
    bg="#0B6E4F",
    fg="white",
    font=("Arial", 10)
)

footer_label.pack(pady=5)


# -----------------------------
# Run Application
# -----------------------------

root.mainloop()