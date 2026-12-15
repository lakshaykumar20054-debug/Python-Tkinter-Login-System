"""
Interactive Login System Using Python Tkinter
A desktop GUI learning project with validation and password tools.

Demo credentials:
    Username: admin
    Password: admin123

Educational demo only. This application does not connect to a real
authentication service and must not be used for real accounts.
"""

import tkinter as tk
from tkinter import messagebox


class LoginApp:
    """Build and manage the interactive login window."""

    DEMO_USERNAME = "admin"
    DEMO_PASSWORD = "admin123"
    MAX_ATTEMPTS = 3

    BG = "#0B1220"
    PANEL = "#111C2E"
    INPUT_BG = "#1B2940"
    TEXT = "#EAF2F8"
    MUTED = "#91A4B7"
    ACCENT = "#19C3B3"
    ACCENT_HOVER = "#12A99B"

    def __init__(self, root):
        self.root = root
        self.root.title("Interactive Login System")
        self.root.geometry("460x680")
        self.root.minsize(390, 620)
        self.root.configure(bg=self.BG)

        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        self.show_password_var = tk.BooleanVar(value=False)
        self.remember_var = tk.BooleanVar(value=False)

        self.failed_attempts = 0
        self.locked = False
        self.saved_username = ""

        self._build_interface()
        self.root.bind("<Return>", lambda _event: self.login())
        self.password_var.trace_add("write", self.update_password_strength)

    def _build_interface(self):
        outer = tk.Frame(self.root, bg=self.BG, padx=28, pady=20)
        outer.pack(fill="both", expand=True)

        tk.Label(
            outer, text="SECURE ACCESS", bg=self.BG, fg=self.ACCENT,
            font=("Segoe UI", 9, "bold")
        ).pack(pady=(5, 7))

        tk.Label(
            outer, text="Welcome Back", bg=self.BG, fg=self.TEXT,
            font=("Segoe UI", 25, "bold")
        ).pack()

        tk.Label(
            outer, text="Sign in to continue to your workspace",
            bg=self.BG, fg=self.MUTED, font=("Segoe UI", 10)
        ).pack(pady=(7, 18))

        card = tk.Frame(outer, bg=self.PANEL, padx=25, pady=23)
        card.pack(fill="x")

        tk.Label(
            card, text="Username", bg=self.PANEL, fg=self.TEXT,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")

        self.username_entry = self._make_entry(card, self.username_var)
        self.username_entry.pack(fill="x", pady=(7, 15))

        tk.Label(
            card, text="Password", bg=self.PANEL, fg=self.TEXT,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")

        self.password_entry = self._make_entry(
            card, self.password_var, show="•"
        )
        self.password_entry.pack(fill="x", pady=(7, 7))

        tools_row = tk.Frame(card, bg=self.PANEL)
        tools_row.pack(fill="x")

        tk.Checkbutton(
            tools_row, text="Show password",
            variable=self.show_password_var,
            command=self.toggle_password,
            bg=self.PANEL, fg=self.MUTED,
            activebackground=self.PANEL, activeforeground=self.TEXT,
            selectcolor=self.INPUT_BG, font=("Segoe UI", 9), cursor="hand2"
        ).pack(side="left")

        tk.Checkbutton(
            tools_row, text="Remember username",
            variable=self.remember_var,
            bg=self.PANEL, fg=self.MUTED,
            activebackground=self.PANEL, activeforeground=self.TEXT,
            selectcolor=self.INPUT_BG, font=("Segoe UI", 9), cursor="hand2"
        ).pack(side="right")

        strength_row = tk.Frame(card, bg=self.PANEL)
        strength_row.pack(fill="x", pady=(9, 2))
        tk.Label(
            strength_row, text="PASSWORD STRENGTH",
            bg=self.PANEL, fg=self.MUTED, font=("Segoe UI", 8, "bold")
        ).pack(side="left")
        self.strength_label = tk.Label(
            strength_row, text="Not entered", bg=self.PANEL,
            fg=self.MUTED, font=("Segoe UI", 8, "bold")
        )
        self.strength_label.pack(side="right")

        self.strength_track = tk.Frame(card, bg=self.INPUT_BG, height=5)
        self.strength_track.pack(fill="x", pady=(3, 17))
        self.strength_track.pack_propagate(False)
        self.strength_bar = tk.Frame(self.strength_track, bg=self.MUTED, width=0)
        self.strength_bar.pack(side="left", fill="y")

        self.login_button = tk.Button(
            card, text="LOGIN", command=self.login,
            bg=self.ACCENT, fg="#071521",
            activebackground=self.ACCENT_HOVER,
            activeforeground="#071521", relief="flat", bd=0,
            font=("Segoe UI", 10, "bold"), cursor="hand2", pady=12
        )
        self.login_button.pack(fill="x", pady=(0, 9))

        tk.Button(
            card, text="Reset Form", command=self.reset_form,
            bg=self.INPUT_BG, fg=self.TEXT,
            activebackground="#263954", activeforeground=self.TEXT,
            relief="flat", bd=0, font=("Segoe UI", 9, "bold"),
            cursor="hand2", pady=10
        ).pack(fill="x")

        self.status_label = tk.Label(
            card, text="Ready. Enter your demo credentials.",
            bg=self.PANEL, fg=self.MUTED, font=("Segoe UI", 9),
            wraplength=310, justify="left"
        )
        self.status_label.pack(anchor="w", pady=(14, 0))

        tk.Label(
            outer, text="DEMO LOGIN  •  admin / admin123",
            bg=self.BG, fg=self.MUTED, font=("Segoe UI", 9)
        ).pack(pady=(15, 4))

        tk.Label(
            outer, text="3 attempts allowed  ·  Enter key supported",
            bg=self.BG, fg="#647A90", font=("Segoe UI", 8)
        ).pack()

        self.username_entry.focus_set()

    def _make_entry(self, parent, variable, show=None):
        return tk.Entry(
            parent, textvariable=variable, show=show or "",
            bg=self.INPUT_BG, fg=self.TEXT, insertbackground=self.TEXT,
            relief="flat", bd=0, font=("Segoe UI", 11),
            highlightthickness=1, highlightbackground="#263954",
            highlightcolor=self.ACCENT
        )

    def toggle_password(self):
        self.password_entry.configure(
            show="" if self.show_password_var.get() else "•"
        )

    def update_password_strength(self, *_args):
        password = self.password_var.get()
        if not password:
            label, color, width = "Not entered", self.MUTED, 0
        else:
            score = sum((
                len(password) >= 8,
                any(c.islower() for c in password),
                any(c.isupper() for c in password),
                any(c.isdigit() for c in password),
                any(not c.isalnum() for c in password),
            ))
            if score <= 2:
                label, color, width = "Weak", "#F87171", 25
            elif score <= 4:
                label, color, width = "Medium", "#FBBF24", 60
            else:
                label, color, width = "Strong", self.ACCENT, 100
        self.strength_label.configure(text=label, fg=color)
        self.strength_bar.configure(bg=color)
        self.strength_track.update_idletasks()
        self.strength_bar.configure(
            width=int(self.strength_track.winfo_width() * width / 100)
        )

    def login(self):
        if self.locked:
            self.status_label.configure(
                text="Login locked after 3 failed attempts. Restart the app to try again.",
                fg="#F87171"
            )
            return

        username = self.username_var.get().strip()
        password = self.password_var.get()

        if not username or not password:
            self.status_label.configure(
                text="Please enter both username and password.",
                fg="#FBBF24"
            )
            return

        if username == self.DEMO_USERNAME and password == self.DEMO_PASSWORD:
            self.saved_username = username if self.remember_var.get() else ""
            self.status_label.configure(
                text="Login successful. Welcome, " + username + "!",
                fg=self.ACCENT
            )
            messagebox.showinfo(
                "Login Successful",
                "Welcome, " + username + "! Demo login completed."
            )
            return

        self.failed_attempts += 1
        remaining = self.MAX_ATTEMPTS - self.failed_attempts

        if remaining <= 0:
            self.locked = True
            self.login_button.configure(state="disabled", bg="#475569")
            self.status_label.configure(
                text="Access locked after 3 incorrect attempts. Restart the app to reset.",
                fg="#F87171"
            )
            messagebox.showerror(
                "Login Locked",
                "Too many incorrect attempts. Restart the application to try again."
            )
        else:
            self.status_label.configure(
                text=f"Incorrect details. {remaining} attempt(s) remaining.",
                fg="#F87171"
            )
            messagebox.showerror(
                "Login Failed",
                f"Invalid username or password. {remaining} attempt(s) remaining."
            )

    def reset_form(self):
        self.username_var.set(self.saved_username)
        self.password_var.set("")
        self.show_password_var.set(False)
        self.toggle_password()
        self.status_label.configure(
            text="Form cleared. Login attempt counter is unchanged.",
            fg=self.MUTED
        )
        self.username_entry.focus_set()


def main():
    root = tk.Tk()
    LoginApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
