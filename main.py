import tkinter as tk
import hashlib
import keyboard
import ctypes
import sys

PASSWORD_HASH = hashlib.sha256(b"твой_пароль_здесь").hexdigest()

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False

def check_password():
    entered = entry.get()
    if hashlib.sha256(entered.encode()).hexdigest() == PASSWORD_HASH:
        keyboard.unhook_all()
        root.destroy()
    else:
        entry.delete(0, tk.END)
        label.config(text="Неверный пароль")

def block_keys():
    for combo in ("alt+tab", "alt+f4", "windows", "ctrl+esc",
                  "ctrl+shift+esc", "alt+esc", "win+d", "win+r"):
        try:
            keyboard.block_key(combo)
        except Exception:
            pass

if not is_admin():
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, " ".join(sys.argv), None, 1)
    sys.exit()

root = tk.Tk()
root.attributes("-fullscreen", True)
root.attributes("-topmost", True)
root.overrideredirect(True)
root.configure(bg="black")

root.protocol("WM_DELETE_WINDOW", lambda: None)
root.bind("<Alt-F4>", lambda e: "break")
root.bind("<Escape>", lambda e: "break")

label = tk.Label(root, text="Введите пароль", fg="white", bg="black",
                 font=("Arial", 28))
label.pack(pady=100)

entry = tk.Entry(root, show="*", font=("Arial", 22), justify="center")
entry.pack(pady=20)
entry.focus_force()

tk.Button(root, text="ОК", command=check_password,
          font=("Arial", 18)).pack(pady=15)

block_keys()
root.mainloop()
