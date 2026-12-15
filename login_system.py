"""
Interactive Login System Using Python Tkinter
A beginner-friendly desktop GUI demonstration.

Demo credentials:
    Username: admin
    Password: admin123

This is a learning project. It does not connect to a real authentication
service and should not be used to protect real accounts or sensitive data.
"""

import tkinter as tk
from tkinter import messagebox


class LoginApp:
    """Build and manage the interactive login window."""

    DEMO_USERNAME = "admin"
    DEMO_PASSWORD = "admin123"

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
        self.root.geometry("440x560")
        self.root.minsize(380, 500)
        self.root.configure(bg=self.BG)

        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        self.show_password_var = tk.BooleanVar(value=False)

        self._build_interface()
        self.root.bind("<Return>", lambda _event: self.login())

    def _build_interface(self):
        """Create all widgets and arrange them in the window."""
        outer = tk.Frame(self.root, bg=self.BG, padx=28, pady=24)
        outer.pack(fill="both", expand=True)

        brand = tk.Label(
            outer, text="SECURE ACCESS", bg=self.BG, fg=self.ACCENT,
            font=("Segoe UI", 9, "bold")
        )
        brand.pack(pady=(12, 8))

        tk.Label(
            outer, text="Welcome Back", bg=self.BG, fg=self.TEXT,
            font=("Segoe UI", 25, "bold")
        ).pack()

        tk.Label(
            outer, text="Sign in to continue to your workspace",
            bg=self.BG, fg=self.MUTED, font=("Segoe UI", 10)
        ).pack(pady=(7, 24))

        card = tk.Frame(outer, bg=self.PANEL, padx=26, pady=26)
        card.pack(fill="x")

        tk.Label(
            card, text="Username", bg=self.PANEL, fg=self.TEXT,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")

        self.username_entry = self._make_entry(
            card, self.username_var, show=None
        )
        self.username_entry.pack(fill="x", pady=(8, 18))

        tk.Label(
            card, text="Password", bg=self.PANEL, fg=self.TEXT,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")

        self.password_entry = self._make_entry(
            card, self.password_var, show="•"
        )
        self.password_entry.pack(fill="x", pady=(8, 8))

        show_check = tk.Checkbutton(
            card,
            text="Show password",
            variable=self.show_password_var,
            command=self.toggle_password,
            bg=self.PANEL,
            fg=self.MUTED,
            activebackground=self.PANEL,
            activeforeground=self.TEXT,
            selectcolor=self.INPUT_BG,
            font=("Segoe UI", 9),
            cursor="hand2"
        )
        show_check.pack(anchor="w", pady=(0, 20))

        self.login_button = tk.Button(
            card,
            text="LOGIN",
            command=self.login,
            bg=self.ACCENT,
            fg="#071521",
            activebackground=self.ACCENT_HOVER,
            activeforeground="#071521",
            relief="flat",
            bd=0,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
            pady=12
        )
        self.login_button.pack(fill="x", pady=(0, 10))

        reset_button = tk.Button(
            card,
            text="Reset Form",
            command=self.reset_form,
            bg=self.INPUT_BG,
            fg=self.TEXT,
            activebackground="#263954",
            activeforeground=self.TEXT,
            relief="flat",
            bd=0,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
            pady=10
        )
        reset_button.pack(fill="x")

        tk.Label(
            outer,
            text="DEMO LOGIN  •  admin / admin123",
            bg=self.BG,
            fg=self.MUTED,
            font=("Segoe UI", 9)
        ).pack(pady=(20, 5))

        tk.Label(
            outer,
            text="Built with Python and Tkinter",
            bg=self.BG,
            fg="#647A90",
            font=("Segoe UI", 8)
        ).pack()

        self.username_entry.focus_set()

    def _make_entry(self, parent, variable, show):
        """Return a consistently styled input field."""
        return tk.Entry(
            parent,
            textvariable=variable,
            show=show or "",
            bg=self.INPUT_BG,
            fg=self.TEXT,
            insertbackground=self.TEXT,
            relief="flat",
            bd=0,
            font=("Segoe UI", 11),
            highlightthickness=1,
            highlightbackground="#263954",
            highlightcolor=self.ACCENT
        )

    def toggle_password(self):
        """Show or mask the password based on the checkbox."""
        self.password_entry.configure(
            show="" if self.show_password_var.get() else "•"
        )

    def login(self):
        """Validate the demo credentials and display feedback."""
        username = self.username_var.get().strip()
        password = self.password_var.get()

        if not username or not password:
            messagebox.showwarning(
                "Missing Details",
                "Please enter both your username and password."
            )
            return

        if (username == self.DEMO_USERNAME
                and password == self.DEMO_PASSWORD):
            messagebox.showinfo(
                "Login Successful",
                f"Welcome, {username}! You have logged in successfully."
            )
        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid username or password. Please try again."
            )

    def reset_form(self):
        """Clear both fields and restore the default password visibility."""
        self.username_var.set("")
        self.password_var.set("")
        self.show_password_var.set(False)
        self.toggle_password()
        self.username_entry.focus_set()


def main():
    root = tk.Tk()
    LoginApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
