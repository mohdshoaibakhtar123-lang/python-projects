import tkinter as tk
from tkinter import messagebox

# ------------------ MAIN WINDOW ------------------
root = tk.Tk()
root.title("PC Basic System Support")
root.geometry("600x500")
root.resizable(False, False)

# ------------------ FUNCTION TO SWITCH PAGES ------------------
def show_frame(frame):
    frame.tkraise()

# ------------------ PAGE 1 (LOGIN) ------------------
login_frame = tk.Frame(root)
login_frame.grid(row=0, column=0, sticky="nsew")

tk.Label(login_frame, text="PC Basic System Support", font=("Arial", 18, "bold")).pack(pady=20)

tk.Label(login_frame, text="Username").pack()
username_entry = tk.Entry(login_frame)
username_entry.pack()

tk.Label(login_frame, text="Password").pack()
password_entry = tk.Entry(login_frame, show="*")
password_entry.pack()

def login():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if username == "" or password == "":
        messagebox.showerror("Error", "Enter valid username and password")
    else:
        welcome_label.config(text=f"Welcome, {username}")
        show_frame(main_frame)

tk.Button(login_frame, text="Login", command=login, bg="green", fg="white").pack(pady=20)

# ------------------ PAGE 2 (MAIN APP) ------------------
main_frame = tk.Frame(root)
main_frame.grid(row=0, column=0, sticky="nsew")

welcome_label = tk.Label(main_frame, text="", font=("Arial", 14, "bold"))
welcome_label.pack(pady=10)

output = tk.Text(main_frame, height=10, width=70, wrap="word")
output.pack(pady=10)

def show_text(text):
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)

# ------------------ BUTTON FUNCTIONS ------------------

def power_on():
    show_text(
        "Power On\n\n"
        "On the top left side of your keyboard you can see the power button.\n"
        "Click it to start your PC."
    )

def wifi_connect():
    show_text(
        "WiFi Connect\n\n"
        "On the bottom right side of your screen you can see the WiFi icon.\n"
        "Click on it to access the internet."
    )

def open_chrome():
    show_text(
        "Open Chrome\n\n"
        "On your desktop screen you can see an icon named Google Chrome.\n"
        "Double click to open Chrome."
    )

def youtube():
    show_text(
        "Search YouTube\n\n"
        "Open Chrome and type YouTube in the search bar."
    )

def vs_code():
    show_text(
        "Download VS Code\n\n"
        "Open Chrome and search 'VS Code download'.\n"
        "Click the official website, download, install, and start coding."
    )

def shutdown():
    show_text(
        "Shutdown Laptop / Power Off\n\n"
        "Press Windows key → Click Power icon → Select Shutdown.\n"
        "Your PC will turn off."
    )

# ------------------ EXIT FUNCTION ------------------
def exit_app():
    if messagebox.askyesno("Exit", "Do you really want to exit?"):
        root.destroy()

# ------------------ LOGOUT FUNCTION ------------------
def logout():
    if messagebox.askyesno("Logout", "Do you want to go back to login page?"):
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
        output.delete("1.0", tk.END)
        show_frame(login_frame)

# ------------------ BUTTONS ------------------
btn_frame = tk.Frame(main_frame)
btn_frame.pack(pady=5)

buttons = [
    ("Power On", power_on),
    ("WiFi Connect", wifi_connect),
    ("Open Chrome", open_chrome),
    ("Search YouTube", youtube),
    ("Download VS Code", vs_code),
    ("Shutdown", shutdown)
]

for text, cmd in buttons:
    tk.Button(btn_frame, text=text, width=25, command=cmd).pack(pady=2)

# Exit + Logout Buttons
tk.Button(btn_frame, text="Logout", width=25, command=logout, bg="orange").pack(pady=5)
tk.Button(btn_frame, text="Exit", width=25, command=exit_app, bg="red", fg="white").pack(pady=5)

# ------------------ START WITH LOGIN PAGE ------------------
show_frame(login_frame)

# ------------------ RUN ------------------
root.mainloop()