import tkinter as tk
from tkinter import messagebox, ttk


APP_TITLE = "Caesar Cipher Encryption & Decryption Tool"
PROJECT_HEADING = (
    "Project 2 - Basic Encryption & Decryption\n"
    "DecodeLabs Cyber Security Internship 2026"
)

app = None
input_text = None
shift_entry = None
original_output = None
encrypted_output = None
decrypted_output = None
status_var = None


def caesar_cipher(text, shift):
    """Encrypt or decrypt text using a Caesar Cipher shift."""
    result = []

    for char in text:
        # Rotate uppercase letters within A-Z using ord(), chr(), and modulo 26.
        if char.isupper():
            base = ord("A")
            shifted = (ord(char) - base + shift) % 26
            result.append(chr(base + shifted))
        # Rotate lowercase letters within a-z using the same ASCII math.
        elif char.islower():
            base = ord("a")
            shifted = (ord(char) - base + shift) % 26
            result.append(chr(base + shifted))
        # Preserve spaces, numbers, and punctuation exactly as entered.
        else:
            result.append(char)

    return "".join(result)


def encrypt_text():
    """Read the input, validate it, and show the encrypted output."""
    plaintext = input_text.get("1.0", tk.END).rstrip("\n")
    shift_value = shift_entry.get().strip()

    if not plaintext:
        status_var.set("Please enter text to encrypt.")
        messagebox.showwarning("Missing Text", "Enter plaintext before encrypting.")
        return

    if not shift_value:
        status_var.set("Please enter a shift key.")
        messagebox.showwarning("Missing Shift Key", "Enter a shift key before encrypting.")
        return

    try:
        shift = int(shift_value)
    except ValueError:
        status_var.set("Shift key must be a whole number.")
        messagebox.showerror("Invalid Shift Key", "Shift key must be a valid integer.")
        return

    encrypted = caesar_cipher(plaintext, shift)

    original_output.config(state="normal")
    encrypted_output.config(state="normal")
    decrypted_output.config(state="normal")

    original_output.delete("1.0", tk.END)
    encrypted_output.delete("1.0", tk.END)
    decrypted_output.delete("1.0", tk.END)

    original_output.insert(tk.END, plaintext)
    encrypted_output.insert(tk.END, encrypted)
    decrypted_output.insert(tk.END, caesar_cipher(encrypted, -shift))

    original_output.config(state="disabled")
    encrypted_output.config(state="disabled")
    decrypted_output.config(state="disabled")

    app.clipboard_clear()
    app.last_result = encrypted
    status_var.set("Text encrypted successfully.")


def decrypt_text():
    """Read the input, validate it, and show the decrypted output."""
    cipher_text = input_text.get("1.0", tk.END).rstrip("\n")
    shift_value = shift_entry.get().strip()

    if not cipher_text:
        status_var.set("Please enter text to decrypt.")
        messagebox.showwarning("Missing Text", "Enter ciphertext before decrypting.")
        return

    if not shift_value:
        status_var.set("Please enter a shift key.")
        messagebox.showwarning("Missing Shift Key", "Enter a shift key before decrypting.")
        return

    try:
        shift = int(shift_value)
    except ValueError:
        status_var.set("Shift key must be a whole number.")
        messagebox.showerror("Invalid Shift Key", "Shift key must be a valid integer.")
        return

    decrypted = caesar_cipher(cipher_text, -shift)

    original_output.config(state="normal")
    encrypted_output.config(state="normal")
    decrypted_output.config(state="normal")

    original_output.delete("1.0", tk.END)
    encrypted_output.delete("1.0", tk.END)
    decrypted_output.delete("1.0", tk.END)

    original_output.insert(tk.END, cipher_text)
    encrypted_output.insert(tk.END, caesar_cipher(decrypted, shift))
    decrypted_output.insert(tk.END, decrypted)

    original_output.config(state="disabled")
    encrypted_output.config(state="disabled")
    decrypted_output.config(state="disabled")

    app.clipboard_clear()
    app.last_result = decrypted
    status_var.set("Text decrypted successfully.")


def copy_result():
    """Copy the most recent result to the clipboard."""
    result = getattr(app, "last_result", "").strip()
    if not result:
        status_var.set("No result available to copy.")
        messagebox.showinfo("Nothing to Copy", "Encrypt or decrypt text before copying.")
        return

    app.clipboard_clear()
    app.clipboard_append(result)
    app.update()
    status_var.set("Result copied to clipboard.")


def clear_fields():
    """Reset inputs, outputs, clipboard state, and status text."""
    input_text.delete("1.0", tk.END)
    shift_entry.delete(0, tk.END)

    for widget in (original_output, encrypted_output, decrypted_output):
        widget.config(state="normal")
        widget.delete("1.0", tk.END)
        widget.config(state="disabled")

    app.last_result = ""
    status_var.set("Fields cleared. Ready for new input.")


def create_output_box(parent, title, row):
    ttk.Label(parent, text=title, style="Section.TLabel").grid(row=row, column=0, sticky="w", pady=(0, 8))
    widget = tk.Text(
        parent,
        height=5,
        wrap="word",
        font=("Consolas", 11),
        bg="#f8fbff",
        fg="#102a43",
        relief="solid",
        bd=1,
        state="disabled",
    )
    widget.grid(row=row + 1, column=0, sticky="nsew", pady=(0, 18))
    return widget


def build_app():
    """Create the full Tkinter interface and return the root window."""
    global app, input_text, shift_entry
    global original_output, encrypted_output, decrypted_output, status_var

    app = tk.Tk()
    app.title(APP_TITLE)
    app.geometry("900x700")
    app.minsize(820, 640)
    app.configure(bg="#f3f6fb")
    app.last_result = ""

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Card.TFrame", background="#ffffff")
    style.configure("Header.TLabel", background="#f3f6fb", foreground="#102a43", font=("Segoe UI", 18, "bold"))
    style.configure("SubHeader.TLabel", background="#f3f6fb", foreground="#486581", font=("Segoe UI", 11))
    style.configure("Section.TLabel", background="#ffffff", foreground="#102a43", font=("Segoe UI", 11, "bold"))
    style.configure("Status.TLabel", background="#d9eaf7", foreground="#0b3954", font=("Segoe UI", 10, "bold"))
    style.configure("Primary.TButton", font=("Segoe UI", 10, "bold"), padding=8)
    style.configure("Secondary.TButton", font=("Segoe UI", 10), padding=8)

    main_frame = ttk.Frame(app, padding=24, style="Card.TFrame")
    main_frame.pack(fill="both", expand=True, padx=24, pady=24)

    header_label = ttk.Label(main_frame, text=APP_TITLE, style="Header.TLabel")
    header_label.pack(anchor="center", pady=(0, 8))

    project_label = ttk.Label(main_frame, text=PROJECT_HEADING, style="SubHeader.TLabel", justify="center")
    project_label.pack(anchor="center", pady=(0, 24))

    input_section = ttk.Frame(main_frame, padding=18, style="Card.TFrame")
    input_section.pack(fill="x", pady=(0, 18))

    ttk.Label(input_section, text="Enter Text", style="Section.TLabel").grid(row=0, column=0, sticky="w")
    input_text = tk.Text(
        input_section,
        height=7,
        wrap="word",
        font=("Consolas", 11),
        bg="#f8fbff",
        fg="#102a43",
        relief="solid",
        bd=1,
    )
    input_text.grid(row=1, column=0, columnspan=5, sticky="nsew", pady=(8, 16))

    ttk.Label(input_section, text="Shift Key", style="Section.TLabel").grid(row=2, column=0, sticky="w")
    shift_entry = ttk.Entry(input_section, width=18, font=("Segoe UI", 11))
    shift_entry.grid(row=3, column=0, sticky="w", pady=(8, 0))

    encrypt_button = ttk.Button(input_section, text="Encrypt", command=encrypt_text, style="Primary.TButton")
    encrypt_button.grid(row=3, column=1, padx=10, sticky="ew")

    decrypt_button = ttk.Button(input_section, text="Decrypt", command=decrypt_text, style="Primary.TButton")
    decrypt_button.grid(row=3, column=2, padx=10, sticky="ew")

    copy_button = ttk.Button(input_section, text="Copy Result", command=copy_result, style="Secondary.TButton")
    copy_button.grid(row=3, column=3, padx=(10, 0), sticky="ew")

    clear_button = ttk.Button(input_section, text="Clear", command=clear_fields, style="Secondary.TButton")
    clear_button.grid(row=3, column=4, padx=(10, 0), sticky="ew")

    input_section.columnconfigure(0, weight=1)
    input_section.rowconfigure(1, weight=1)

    output_section = ttk.Frame(main_frame, padding=18, style="Card.TFrame")
    output_section.pack(fill="both", expand=True)

    original_output = create_output_box(output_section, "Original Text", 0)
    encrypted_output = create_output_box(output_section, "Encrypted Text", 2)
    decrypted_output = create_output_box(output_section, "Decrypted Text", 4)

    output_section.columnconfigure(0, weight=1)
    output_section.rowconfigure(1, weight=1)
    output_section.rowconfigure(3, weight=1)
    output_section.rowconfigure(5, weight=1)

    status_var = tk.StringVar(value="Ready. Enter text and a shift key to begin.")
    status_label = ttk.Label(main_frame, textvariable=status_var, style="Status.TLabel", anchor="w", padding=10)
    status_label.pack(fill="x", pady=(18, 0))

    return app


if __name__ == "__main__":
    build_app().mainloop()
