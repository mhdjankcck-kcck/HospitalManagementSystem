import tkinter as tk
from tkinter import ttk, messagebox
from database import connect_db


# -----------------------------
# Main Window
# -----------------------------

root = tk.Tk()

root.title("Billing Management")

root.geometry("1200x700")

root.configure(bg="#ECF0F1")

root.resizable(False, False)



# -----------------------------
# Heading
# -----------------------------

heading = tk.Label(
    root,
    text="💳 Billing Management",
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



# Bill ID

tk.Label(
    left,
    text="Bill ID",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=30)


bill_id = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

bill_id.place(x=170,y=30)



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



# Doctor Fee

tk.Label(
    left,
    text="Doctor Fee",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=130)


doctor_fee = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

doctor_fee.place(x=170,y=130)



# Medicine Charge

tk.Label(
    left,
    text="Medicine Charge",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=180)


medicine_charge = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

medicine_charge.place(x=170,y=180)



# Test Charge

tk.Label(
    left,
    text="Test Charge",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=230)


test_charge = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

test_charge.place(x=170,y=230)



# Total Amount

tk.Label(
    left,
    text="Total Amount",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=280)


total_amount = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

total_amount.place(x=170,y=280)



# Bill Date

tk.Label(
    left,
    text="Bill Date",
    font=("Arial",12,"bold"),
    bg="white"
).place(x=20,y=330)


bill_date = tk.Entry(
    left,
    font=("Arial",12),
    width=25
)

bill_date.place(x=170,y=330)
# -----------------------------
# Functions
# -----------------------------


def add_bill():

    conn = connect_db()

    if conn is None:
        return

    cursor = conn.cursor()


    sql = """
    INSERT INTO bills
    (bill_id, patient_id, doctor_fee, medicine_charge, test_charge, total_amount, bill_date)
    VALUES (%s,%s,%s,%s,%s,%s,%s)
    """


    values = (
        bill_id.get(),
        patient_id.get(),
        doctor_fee.get(),
        medicine_charge.get(),
        test_charge.get(),
        total_amount.get(),
        bill_date.get()
    )


    try:

        cursor.execute(sql, values)

        conn.commit()


        messagebox.showinfo(
            "Success",
            "Bill Added Successfully"
        )


        clear_fields()
        view_bills()


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


    finally:

        cursor.close()
        conn.close()



def update_bill():

    conn = connect_db()

    if conn is None:
        return


    cursor = conn.cursor()


    sql = """
    UPDATE bills
    SET patient_id=%s,
        doctor_fee=%s,
        medicine_charge=%s,
        test_charge=%s,
        total_amount=%s,
        bill_date=%s
    WHERE bill_id=%s
    """


    values = (
        patient_id.get(),
        doctor_fee.get(),
        medicine_charge.get(),
        test_charge.get(),
        total_amount.get(),
        bill_date.get(),
        bill_id.get()
    )


    try:

        cursor.execute(sql, values)

        conn.commit()


        messagebox.showinfo(
            "Success",
            "Bill Updated Successfully"
        )


        clear_fields()
        view_bills()


    except Exception as e:

        messagebox.showerror(
            "Database Error",
            str(e)
        )


    finally:

        cursor.close()
        conn.close()



def delete_bill():

    conn = connect_db()

    if conn is None:
        return


    cursor = conn.cursor()


    try:

        cursor.execute(
            "DELETE FROM bills WHERE bill_id=%s",
            (bill_id.get(),)
        )


        conn.commit()


        messagebox.showinfo(
            "Success",
            "Bill Deleted Successfully"
        )


        clear_fields()
        view_bills()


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

    bill_id.delete(0, tk.END)
    patient_id.delete(0, tk.END)
    doctor_fee.delete(0, tk.END)
    medicine_charge.delete(0, tk.END)
    test_charge.delete(0, tk.END)
    total_amount.delete(0, tk.END)
    bill_date.delete(0, tk.END)



# -----------------------------
# View Bills
# -----------------------------

def view_bills():

    conn = connect_db()

    if conn is None:
        return


    try:

        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM bills"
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
    command=add_bill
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
    command=update_bill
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
    command=delete_bill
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
    text="Bill Records",
    font=("Arial",18,"bold"),
    bg="white",
    fg="#145A32"
)

title.pack(
    pady=10
)



columns = (
    "Bill ID",
    "Patient ID",
    "Doctor Fee",
    "Medicine",
    "Test",
    "Total",
    "Date"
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
# Run Application
# -----------------------------

view_bills()

root.mainloop()