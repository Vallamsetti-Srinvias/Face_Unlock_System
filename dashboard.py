import tkinter as tk
from tkinter import messagebox

def logout():
    root.destroy()

def show_dashboard():
    global root
    root = tk.Tk()
    root.title("Secret Dashboard")
    root.geometry("600x400")
    root.configure(bg="#1e1e2e")  # Dark theme background

    # Header
    header = tk.Label(root, text="ACCESS GRANTED", font=("Helvetica", 24, "bold"), fg="#a6e3a1", bg="#1e1e2e")
    header.pack(pady=40)

    # Welcome Message
    welcome = tk.Label(root, text="Welcome to your secure area.", font=("Helvetica", 14), fg="#cdd6f4", bg="#1e1e2e")
    welcome.pack(pady=10)

    # Secret Content (Placeholder)
    secret_frame = tk.Frame(root, bg="#313244", bd=2, relief="groove")
    secret_frame.pack(pady=20, padx=20, fill="both", expand=True)

    secret_label = tk.Label(secret_frame, text="CONFIDENTIAL DATA:\n\n- Project Alpha: 90% Complete\n- Next Meeting: Tomorrow 10 AM\n- Coffee Level: Critical", 
                            font=("Courier", 12), fg="#f38ba8", bg="#313244", justify="left")
    secret_label.pack(pady=20)

    # Logout Button
    btn_logout = tk.Button(root, text="Lock System", command=logout, font=("Helvetica", 12, "bold"), bg="#f38ba8", fg="#1e1e2e", activebackground="#eba0ac")
    btn_logout.pack(pady=20)

    root.mainloop()

def run():
    show_dashboard()

if __name__ == "__main__":
    run()
