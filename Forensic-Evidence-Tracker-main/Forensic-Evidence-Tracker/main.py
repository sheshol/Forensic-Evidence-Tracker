import tkinter as tk
from tkinter import messagebox, ttk
import database

# 1. Create the MAIN window
root = tk.Tk()
root.title("Forensic Evidence Tracker")
root.geometry("1100x700")
root.configure(bg="#F1F5F9")

# 2. Hide it initially
root.withdraw()

# 3. The Login Function
def show_login():
    login_window = tk.Toplevel(root)
    login_window.title("GCSec Secure Login")
    login_window.geometry("300x220")
    login_window.configure(bg="#1F2937")
    login_window.grab_set() 

    tk.Label(login_window, text="GCSec Admin Login", font=("Arial", 12, "bold"), bg="#1F2937", fg="white").pack(pady=10)
    
    tk.Label(login_window, text="Username:", bg="#1F2937", fg="white").pack()
    user_entry = tk.Entry(login_window)
    user_entry.pack(pady=2)
    
    tk.Label(login_window, text="Password:", bg="#1F2937", fg="white").pack()
    pass_entry = tk.Entry(login_window, show="*")
    pass_entry.pack(pady=2)

    def attempt_login():
        if user_entry.get() == "admin" and pass_entry.get() == "gcsec123":
            login_window.destroy()
            root.deiconify() 
        else:
            messagebox.showerror("Access Denied", "Invalid username or password.")

    tk.Button(login_window, text="Login", command=attempt_login, bg="#2563EB", fg="white").pack(pady=15)

# =========================================================
# 4. BUILD THE FULL GUI (DASHBOARD)
# =========================================================
database.init_db()

# --- Sidebar ---
sidebar = tk.Frame(root, bg="#1F2937", width=230)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(sidebar, text="FORENSIC\nEVIDENCE TRACKER", font=("Arial", 16, "bold"), bg="#1F2937", fg="white").pack(pady=40)

# --- Main Content Area ---
content = tk.Frame(root, bg="#F1F5F9")
content.pack(side="right", fill="both", expand=True)

tk.Label(content, text="Dashboard", font=("Arial", 26, "bold"), bg="#F1F5F9", fg="#1E293B").pack(anchor="w", padx=30, pady=(30, 0))
tk.Label(content, text="Digital Forensic Investigation Portal", font=("Arial", 11), bg="#F1F5F9", fg="#64748B").pack(anchor="w", padx=30, pady=(0, 20))

cards_frame = tk.Frame(content, bg="#F1F5F9")
cards_frame.pack(anchor="w", padx=30, pady=10)

# USING STRINGVAR TO GUARANTEE NUMBERS SHOW UP
case_var = tk.StringVar(value="0")
ev_var = tk.StringVar(value="0")
inv_var = tk.StringVar(value="0")
cus_var = tk.StringVar(value="0")

def create_card(parent, title, color, text_var):
    card = tk.Frame(parent, bg="white", width=180, height=120, relief="flat", bd=1)
    card.pack(side="left", padx=10)
    card.pack_propagate(False)
    
    tk.Label(card, text=title, font=("Arial", 10), bg="white", fg="#64748B").pack(anchor="w", padx=15, pady=(15, 5))
    tk.Label(card, textvariable=text_var, font=("Arial", 28, "bold"), bg="white", fg=color).pack(anchor="w", padx=15)

create_card(cards_frame, "Total Cases", "#2563EB", case_var)
create_card(cards_frame, "Evidence Items", "#9333EA", ev_var)
create_card(cards_frame, "Investigators", "#16A34A", inv_var)
create_card(cards_frame, "Custody Records", "#EA580C", cus_var)

# Function to refresh the dashboard numbers
def refresh_dashboard():
    try:
        case_var.set(str(database.count_records("cases")))
        ev_var.set(str(database.count_records("evidence")))
        inv_var.set(str(database.count_records("investigators")))
        cus_var.set(str(database.count_records("custody")))
    except Exception as e:
        print("Error updating dashboard:", e)

# --- Sidebar Menu Buttons ---
def open_cases():
    database.open_manager(root, "Manage Cases", "cases")
    refresh_dashboard() # Refresh numbers when window closes

def open_evidence():
    database.open_manager(root, "Manage Evidence", "evidence")
    refresh_dashboard()

def open_investigators():
    database.open_manager(root, "Manage Investigators", "investigators")
    refresh_dashboard()

def open_custody():
    database.open_manager(root, "Chain of Custody", "custody")
    refresh_dashboard()

tk.Button(sidebar, text="Dashboard (Refresh)", font=("Arial", 11), bg="#1F2937", fg="white", bd=0, activebackground="#374151", anchor="w", padx=20, command=refresh_dashboard).pack(fill="x", pady=10)

tk.Button(sidebar, text="Cases", font=("Arial", 11), bg="#1F2937", fg="white", bd=0, activebackground="#374151", anchor="w", padx=20, command=open_cases).pack(fill="x", pady=10)

tk.Button(sidebar, text="Evidence", font=("Arial", 11), bg="#1F2937", fg="white", bd=0, activebackground="#374151", anchor="w", padx=20, command=open_evidence).pack(fill="x", pady=10)

tk.Button(sidebar, text="Investigators", font=("Arial", 11), bg="#1F2937", fg="white", bd=0, activebackground="#374151", anchor="w", padx=20, command=open_investigators).pack(fill="x", pady=10)

tk.Button(sidebar, text="Chain of Custody", font=("Arial", 11), bg="#1F2937", fg="white", bd=0, activebackground="#374151", anchor="w", padx=20, command=open_custody).pack(fill="x", pady=10)

tk.Label(sidebar, text="GCSec Digital Forensics", font=("Arial", 9), bg="#1F2937", fg="#9CA3AF").pack(side="bottom", pady=20)

# Initial load of the numbers
refresh_dashboard()

# =========================================================
# 5. START THE APP
# =========================================================
show_login()      
root.mainloop()   