import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


# Main Window
root = tk.Tk()
root.title("Patient Management")
root.geometry("1200x700")
root.configure(bg="#ECF0F1")
root.resizable(False, False)


# Heading
heading = tk.Label(
    root,
    text="👤 Patient Management",
    font=("Arial",24,"bold"),
    bg="#0B6E4F",
    fg="white",
    pady=15
)

heading.pack(fill="x")


# Left Frame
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


tk.Label(
    left,
    text="Patient ID",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=30)


id_entry = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

id_entry.place(x=160,y=30)



tk.Label(
    left,
    text="Patient Name",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=80)


name_entry = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

name_entry.place(x=160,y=80)



tk.Label(
    left,
    text="Age",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=130)


age_entry = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

age_entry.place(x=160,y=130)



tk.Label(
    left,
    text="Gender",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=180)


gender = ttk.Combobox(
    left,
    values=[
        "Male",
        "Female",
        "Other"
    ],
    state="readonly",
    width=22
)

gender.place(x=160,y=180)
gender.current(0)



tk.Label(
    left,
    text="Phone",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=230)


phone_entry = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

phone_entry.place(x=160,y=230)



tk.Label(
    left,
    text="Address",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=280)


address = tk.Text(
    left,
    width=24,
    height=5
)

address.place(x=160,y=280)
# -----------------------------
# Functions
# -----------------------------

def add_patient():

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()

    sql = """
    INSERT INTO patients
    (patient_id, patient_name, age, gender, phone, address)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        id_entry.get(),
        name_entry.get(),
        age_entry.get(),
        gender.get(),
        phone_entry.get(),
        address.get("1.0", tk.END).strip()
    )


    try:

        cursor.execute(sql, values)
        conn.commit()

        messagebox.showinfo(
            "Success",
            "Patient Added Successfully"
        )

        clear_fields()
        view_patients()


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


    finally:

        cursor.close()
        conn.close()



def update_patient():

    conn = connect_db()

    cursor = conn.cursor()


    sql = """
    UPDATE patients
    SET patient_name=%s,
        age=%s,
        gender=%s,
        phone=%s,
        address=%s
    WHERE patient_id=%s
    """


    values = (
        name_entry.get(),
        age_entry.get(),
        gender.get(),
        phone_entry.get(),
        address.get("1.0",tk.END).strip(),
        id_entry.get()
    )


    try:

        cursor.execute(sql, values)
        conn.commit()

        messagebox.showinfo(
            "Success",
            "Patient Updated Successfully"
        )

        clear_fields()
        view_patients()


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


    finally:

        cursor.close()
        conn.close()



def delete_patient():

    conn = connect_db()

    cursor = conn.cursor()


    try:

        cursor.execute(
            "DELETE FROM patients WHERE patient_id=%s",
            (id_entry.get(),)
        )

        conn.commit()


        messagebox.showinfo(
            "Success",
            "Patient Deleted Successfully"
        )


        clear_fields()
        view_patients()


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
    age_entry.delete(0,tk.END)
    phone_entry.delete(0,tk.END)

    gender.current(0)

    address.delete(
        "1.0",
        tk.END
    )



def view_patients():

    conn = connect_db()

    cursor = conn.cursor()


    cursor.execute(
        "SELECT * FROM patients"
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
    command=add_patient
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
    command=update_patient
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
    command=delete_patient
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
    text="Patient Records",
    font=("Arial",18,"bold"),
    bg="white",
    fg="#145A32"
)

title.pack(
    pady=10
)



columns = (
    "ID",
    "Name",
    "Age",
    "Gender",
    "Phone",
    "Address"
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


table.column(
    "Address",
    width=180
)


table.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)# -----------------------------
# Double Click Select Patient
# -----------------------------

def select_patient(event):

    selected = table.focus()

    if not selected:
        return

    values = table.item(
        selected,
        "values"
    )

    clear_fields()

    id_entry.insert(0, values[0])
    name_entry.insert(0, values[1])
    age_entry.insert(0, values[2])
    gender.set(values[3])
    phone_entry.insert(0, values[4])
    address.insert("1.0", values[5])


table.bind(
    "<Double-1>",
    select_patient
)



# -----------------------------
# Footer
# -----------------------------

footer = tk.Label(
    root,
    text="Hospital Management System | Patient Module",
    bg="#0B6E4F",
    fg="white",
    font=("Arial",10)
)

footer.pack(
    side="bottom",
    fill="x"
)



# -----------------------------
# Run Application
# -----------------------------

view_patients()

root.mainloop()
