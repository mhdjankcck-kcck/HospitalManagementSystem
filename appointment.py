import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


# -----------------------------
# Main Window
# -----------------------------

root = tk.Tk()

root.title("Appointment Management")

root.geometry("1200x700")

root.configure(bg="#ECF0F1")

root.resizable(False, False)



# -----------------------------
# Heading
# -----------------------------

heading = tk.Label(
    root,
    text="📅 Appointment Management",
    font=("Arial",24,"bold"),
    bg="#0B6E4F",
    fg="white",
    pady=15
)

heading.pack(fill="x")



# -----------------------------
# Left Frame
# -----------------------------

left = tk.Frame(
    root,
    bg="white",
    bd=2,
    relief="ridge"
)

left.place(
    x=20,
    y=90,
    width=420,
    height=570
)



# Appointment ID

tk.Label(
    left,
    text="Appointment ID",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=30)


appointment_id = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

appointment_id.place(x=170,y=30)



# Patient ID

tk.Label(
    left,
    text="Patient ID",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=80)


patient_id = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

patient_id.place(x=170,y=80)



# Doctor ID

tk.Label(
    left,
    text="Doctor ID",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=130)


doctor_id = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

doctor_id.place(x=170,y=130)



# Date

tk.Label(
    left,
    text="Date",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=180)


date_entry = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

date_entry.place(x=170,y=180)



# Time

tk.Label(
    left,
    text="Time",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=230)


time_entry = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

time_entry.place(x=170,y=230)



# Status

tk.Label(
    left,
    text="Status",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=280)


status = ttk.Combobox(
    left,
    values=[
        "Pending",
        "Completed",
        "Cancelled"
    ],
    state="readonly",
    width=22
)

status.place(x=170,y=280)

status.current(0)
# -----------------------------
# Functions
# -----------------------------

def add_appointment():

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    sql = """
    INSERT INTO appointments
    (appointment_id, patient_id, doctor_id, appointment_date, appointment_time, status)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        appointment_id.get(),
        patient_id.get(),
        doctor_id.get(),
        date_entry.get(),
        time_entry.get(),
        status.get()
    )

    try:

        cursor.execute(sql, values)
        conn.commit()

        messagebox.showinfo(
            "Success",
            "Appointment Added Successfully"
        )

        clear_fields()
        view_appointments()


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


    finally:

        cursor.close()
        conn.close()



def update_appointment():

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()


    sql = """
    UPDATE appointments
    SET patient_id=%s,
        doctor_id=%s,
        appointment_date=%s,
        appointment_time=%s,
        status=%s
    WHERE appointment_id=%s
    """


    values = (
        patient_id.get(),
        doctor_id.get(),
        date_entry.get(),
        time_entry.get(),
        status.get(),
        appointment_id.get()
    )


    try:

        cursor.execute(sql, values)
        conn.commit()


        messagebox.showinfo(
            "Success",
            "Appointment Updated Successfully"
        )


        clear_fields()
        view_appointments()


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


    finally:

        cursor.close()
        conn.close()



def delete_appointment():

    conn = connect_db()

    if conn is None:
        return


    cursor = conn.cursor()


    try:

        cursor.execute(
            "DELETE FROM appointments WHERE appointment_id=%s",
            (appointment_id.get(),)
        )

        conn.commit()


        messagebox.showinfo(
            "Success",
            "Appointment Deleted Successfully"
        )


        clear_fields()
        view_appointments()


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


    finally:

        cursor.close()
        conn.close()
        # -----------------------------
# Clear Fields
# -----------------------------

def clear_fields():

    appointment_id.delete(0, tk.END)
    patient_id.delete(0, tk.END)
    doctor_id.delete(0, tk.END)
    date_entry.delete(0, tk.END)
    time_entry.delete(0, tk.END)

    status.current(0)



# -----------------------------
# View Appointments
# -----------------------------

def view_appointments():

    conn = connect_db()

    if conn is None:
        return


    try:

        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM appointments"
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


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )



# -----------------------------
# Buttons
# -----------------------------

btn_frame = tk.Frame(
    left,
    bg="white"
)

btn_frame.place(
    x=20,
    y=430
)



add_btn = tk.Button(
    btn_frame,
    text="Add",
    width=10,
    bg="#27AE60",
    fg="white",
    font=("Arial",11,"bold"),
    command=add_appointment
)

add_btn.grid(
    row=0,
    column=0,
    padx=5,
    pady=5
)



update_btn = tk.Button(
    btn_frame,
    text="Update",
    width=10,
    bg="#2980B9",
    fg="white",
    font=("Arial",11,"bold"),
    command=update_appointment
)

update_btn.grid(
    row=0,
    column=1,
    padx=5,
    pady=5
)



delete_btn = tk.Button(
    btn_frame,
    text="Delete",
    width=10,
    bg="#C0392B",
    fg="white",
    font=("Arial",11,"bold"),
    command=delete_appointment
)

delete_btn.grid(
    row=1,
    column=0,
    padx=5,
    pady=5
)



clear_btn = tk.Button(
    btn_frame,
    text="Clear",
    width=10,
    bg="#7F8C8D",
    fg="white",
    font=("Arial",11,"bold"),
    command=clear_fields
)

clear_btn.grid(
    row=1,
    column=1,
    padx=5,
    pady=5
)



# -----------------------------
# Right Frame
# -----------------------------

right = tk.Frame(
    root,
    bg="white",
    bd=2,
    relief="ridge"
)

right.place(
    x=470,
    y=90,
    width=700,
    height=570
)



title = tk.Label(
    right,
    text="Appointment Records",
    font=("Arial",18,"bold"),
    bg="white",
    fg="#145A32"
)

title.pack(
    pady=10
)



columns = (
    "Appointment ID",
    "Patient ID",
    "Doctor ID",
    "Date",
    "Time",
    "Status"
)



table = ttk.Treeview(
    right,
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
        width=110
    )



table.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)



# -----------------------------
# Run Application
# -----------------------------

view_appointments()

root.mainloop()
