import tkinter as tk
from tkinter import messagebox

# ---------------- Login Function ----------------

def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "1234":
        messagebox.showinfo("Success", "Login Successful!")
        root.destroy()
        import dashboard
    else:
        messagebox.showerror("Error", "Invalid Username or Password")

# ---------------- Window ----------------

root = tk.Tk()
root.title("Hospital Management System")
root.geometry("900x500")
root.configure(bg="#E8F6F3")
root.resizable(False, False)

# ---------------- Title ----------------

title = tk.Label(
    root,
    text="HOSPITAL MANAGEMENT SYSTEM",
    font=("Arial", 24, "bold"),
    bg="#E8F6F3",
    fg="#00695C"
)
title.pack(pady=30)

# ---------------- Login Frame ----------------

frame = tk.Frame(root, bg="white", bd=2, relief="ridge")
frame.pack(pady=20)

heading = tk.Label(
    frame,
    text="Admin Login",
    font=("Arial", 18, "bold"),
    bg="white"
)
heading.grid(row=0, column=0, columnspan=2, pady=20)

# Username

tk.Label(frame, text="Username", bg="white", font=("Arial",12)).grid(row=1,column=0,padx=20,pady=10)

username_entry = tk.Entry(frame,font=("Arial",12),width=25)
username_entry.grid(row=1,column=1,padx=20)

# Password

tk.Label(frame,text="Password",bg="white",font=("Arial",12)).grid(row=2,column=0,padx=20,pady=10)

password_entry = tk.Entry(frame,font=("Arial",12),width=25,show="*")
password_entry.grid(row=2,column=1,padx=20)

# Button

login_btn = tk.Button(
    frame,
    text="LOGIN",
    bg="#00796B",
    fg="white",
    font=("Arial",12,"bold"),
    width=18,
    command=login
)

login_btn.grid(row=3,column=0,columnspan=2,pady=25)

root.mainloop()