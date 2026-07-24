import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


# -----------------------------
# Main Window
# -----------------------------

root = tk.Tk()

root.title("Reports Management")

root.geometry("1200x700")

root.configure(bg="#ECF0F1")



# -----------------------------
# Heading
# -----------------------------

heading = tk.Label(
    root,
    text="📊 Hospital Reports",
    font=("Arial",24,"bold"),
    bg="#0B6E4F",
    fg="white",
    pady=15
)

heading.pack(fill="x")



# -----------------------------
# Frame
# -----------------------------

frame = tk.Frame(
    root,
    bg="white",
    bd=2,
    relief="ridge"
)

frame.place(
    x=20,
    y=100,
    width=1160,
    height=520
)



# -----------------------------
# Table
# -----------------------------

columns = (
    "ID",
    "Name",
    "Details"
)


table = ttk.Treeview(
    frame,
    columns=columns,
    show="headings"
)


for col in columns:

    table.heading(
        col,
        text=col
    )

    table.column(
        col,
        width=250
    )


table.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)



# -----------------------------
# Report Functions
# -----------------------------

def show_patients():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT patient_id, patient_name, phone FROM patients"
    )

    rows = cursor.fetchall()

    table.delete(
        *table.get_children()
    )


    for row in rows:
        table.insert(
            "",
            tk.END,
            values=row
        )


    cursor.close()
    conn.close()



def show_doctors():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT doctor_id, doctor_name, specialization FROM doctors"
    )

    rows = cursor.fetchall()

    table.delete(
        *table.get_children()
    )


    for row in rows:
        table.insert(
            "",
            tk.END,
            values=row
        )


    cursor.close()
    conn.close()



def show_appointments():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT appointment_id, patient_id, status FROM appointments"
    )

    rows = cursor.fetchall()

    table.delete(
        *table.get_children()
    )


    for row in rows:
        table.insert(
            "",
            tk.END,
            values=row
        )


    cursor.close()
    conn.close()



def show_bills():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT bill_id, patient_id, total_amount FROM bills"
    )

    rows = cursor.fetchall()

    table.delete(
        *table.get_children()
    )


    for row in rows:
        table.insert(
            "",
            tk.END,
            values=row
        )


    cursor.close()
    conn.close()



# -----------------------------
# Buttons
# -----------------------------

btn_frame = tk.Frame(
    root,
    bg="#ECF0F1"
)

btn_frame.pack(
    pady=20
)



tk.Button(
    btn_frame,
    text="👤 Patient Report",
    width=18,
    font=("Arial",11,"bold"),
    bg="#27AE60",
    fg="white",
    command=show_patients
).grid(row=0,column=0,padx=10)



tk.Button(
    btn_frame,
    text="👨‍⚕️ Doctor Report",
    width=18,
    font=("Arial",11,"bold"),
    bg="#2980B9",
    fg="white",
    command=show_doctors
).grid(row=0,column=1,padx=10)



tk.Button(
    btn_frame,
    text="📅 Appointment Report",
    width=18,
    font=("Arial",11,"bold"),
    bg="#8E44AD",
    fg="white",
    command=show_appointments
).grid(row=0,column=2,padx=10)



tk.Button(
    btn_frame,
    text="💳 Billing Report",
    width=18,
    font=("Arial",11,"bold"),
    bg="#C0392B",
    fg="white",
    command=show_bills
).grid(row=0,column=3,padx=10)



root.mainloop()