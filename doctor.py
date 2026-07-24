import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


# -----------------------------
# Main Window
# -----------------------------

root = tk.Tk()
root.title("Doctor Management")
root.geometry("1200x700")
root.configure(bg="#ECF0F1")
root.resizable(False, False)


# -----------------------------
# Heading
# -----------------------------

heading = tk.Label(
    root,
    text="🩺 Doctor Management",
    font=("Arial", 24, "bold"),
    bg="#0B6E4F",
    fg="white",
    pady=15
)

heading.pack(fill="x")


# -----------------------------
# Left Frame
# -----------------------------

left = tk.Frame(root, bg="white", bd=2, relief="ridge")
left.place(x=20, y=90, width=420, height=570)


tk.Label(left, text="Doctor ID",
         font=("Arial",12,"bold"),
         bg="white").place(x=20,y=30)

id_entry = tk.Entry(left, font=("Arial",12), width=25)
id_entry.place(x=160,y=30)



tk.Label(left, text="Doctor Name",
         font=("Arial",12,"bold"),
         bg="white").place(x=20,y=80)

name_entry = tk.Entry(left, font=("Arial",12), width=25)
name_entry.place(x=160,y=80)



tk.Label(left, text="Experience",
         font=("Arial",12,"bold"),
         bg="white").place(x=20,y=130)

experience_entry = tk.Entry(left, font=("Arial",12), width=25)
experience_entry.place(x=160,y=130)



tk.Label(left, text="Specialization",
         font=("Arial",12,"bold"),
         bg="white").place(x=20,y=180)


specialization = ttk.Combobox(
    left,
    values=[
        "Cardiologist",
        "Neurologist",
        "Dentist",
        "Orthopedic",
        "General Physician"
    ],
    state="readonly",
    width=22,
    font=("Arial",11)
)

specialization.place(x=160,y=180)
specialization.current(0)



tk.Label(left, text="Phone",
         font=("Arial",12,"bold"),
         bg="white").place(x=20,y=230)

phone_entry = tk.Entry(left, font=("Arial",12), width=25)
phone_entry.place(x=160,y=230)



tk.Label(left, text="Email",
         font=("Arial",12,"bold"),
         bg="white").place(x=20,y=280)

email_entry = tk.Entry(left, font=("Arial",12), width=25)
email_entry.place(x=160,y=280)



# -----------------------------
# Functions
# -----------------------------


def add_doctor():

    conn = connect_db()

    if conn is None:
        return


    cursor = conn.cursor()


    sql = """
    INSERT INTO doctors
    (doctor_id, doctor_name, experience, specialization, phone, email)
    VALUES (%s,%s,%s,%s,%s,%s)
    """


    values = (
        id_entry.get(),
        name_entry.get(),
        experience_entry.get(),
        specialization.get(),
        phone_entry.get(),
        email_entry.get()
    )


    try:

        cursor.execute(sql, values)
        conn.commit()

        messagebox.showinfo(
            "Success",
            "Doctor Added Successfully"
        )

        clear_fields()
        view_doctors()


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


    finally:

        cursor.close()
        conn.close()



def update_doctor():

    conn = connect_db()

    cursor = conn.cursor()


    sql = """
    UPDATE doctors
    SET doctor_name=%s,
        experience=%s,
        specialization=%s,
        phone=%s,
        email=%s
    WHERE doctor_id=%s
    """


    values = (
        name_entry.get(),
        experience_entry.get(),
        specialization.get(),
        phone_entry.get(),
        email_entry.get(),
        id_entry.get()
    )


    try:

        cursor.execute(sql, values)
        conn.commit()

        messagebox.showinfo(
            "Success",
            "Doctor Updated Successfully"
        )

        clear_fields()
        view_doctors()


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


    finally:

        cursor.close()
        conn.close()



def delete_doctor():

    conn = connect_db()

    cursor = conn.cursor()


    try:

        cursor.execute(
            "DELETE FROM doctors WHERE doctor_id=%s",
            (id_entry.get(),)
        )

        conn.commit()


        messagebox.showinfo(
            "Success",
            "Doctor Deleted Successfully"
        )


        clear_fields()
        view_doctors()


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


    finally:

        cursor.close()
        conn.close()



def clear_fields():

    id_entry.delete(0,tk.END)
    name_entry.delete(0,tk.END)
    experience_entry.delete(0,tk.END)
    phone_entry.delete(0,tk.END)
    email_entry.delete(0,tk.END)

    specialization.current(0)



def view_doctors():

    conn = connect_db()

    cursor = conn.cursor()


    cursor.execute(
        "SELECT * FROM doctors"
    )


    rows = cursor.fetchall()


    table.delete(*table.get_children())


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


btn_frame = tk.Frame(left,bg="white")
btn_frame.place(x=20,y=430)


tk.Button(
    btn_frame,
    text="Add",
    width=10,
    bg="#27AE60",
    fg="white",
    command=add_doctor
).grid(row=0,column=0,padx=5,pady=5)



tk.Button(
    btn_frame,
    text="Update",
    width=10,
    bg="#2980B9",
    fg="white",
    command=update_doctor
).grid(row=0,column=1,padx=5,pady=5)



tk.Button(
    btn_frame,
    text="Delete",
    width=10,
    bg="#C0392B",
    fg="white",
    command=delete_doctor
).grid(row=1,column=0,padx=5,pady=5)



tk.Button(
    btn_frame,
    text="Clear",
    width=10,
    bg="#7F8C8D",
    fg="white",
    command=clear_fields
).grid(row=1,column=1,padx=5,pady=5)



# -----------------------------
# Right Frame
# -----------------------------


right = tk.Frame(root,bg="white",bd=2,relief="ridge")
right.place(x=470,y=90,width=700,height=570)


tk.Label(
    right,
    text="Doctor Records",
    font=("Arial",18,"bold"),
    bg="white"
).pack(pady=10)



columns = (
    "ID",
    "Name",
    "Experience",
    "Specialization",
    "Phone",
    "Email"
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
        width=100
    )


table.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)



# -----------------------------
# Run
# -----------------------------

view_doctors()

root.mainloop()