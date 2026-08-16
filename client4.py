import socket
import tkinter as tk
from tkinter import messagebox


def get_time():

    host = ip_entry.get().strip()
    port = port_entry.get().strip()

    if host == "" or port == "":
        messagebox.showerror("Error", "Enter IP and Port")
        return

    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        client.connect((host, int(port)))

        client.send("TIME".encode())

        current_time = client.recv(1024).decode()

        result.config(text=current_time)

        client.close()

    except Exception as e:
        messagebox.showerror("Connection Error", str(e))


root = tk.Tk()
root.title("Day-Time Client")
root.geometry("400x250")
root.resizable(False, False)

tk.Label(root,
         text="Concurrent Day-Time Client",
         font=("Arial", 16, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame,
         text="IP Address").grid(row=0, column=0, padx=5, pady=5)

ip_entry = tk.Entry(frame, width=20)
ip_entry.insert(0, "127.0.0.1")
ip_entry.grid(row=0, column=1)

tk.Label(frame,
         text="Port").grid(row=1, column=0, padx=5, pady=5)

port_entry = tk.Entry(frame, width=20)
port_entry.insert(0, "5000")
port_entry.grid(row=1, column=1)

tk.Button(root,
          text="Get Current Time",
          command=get_time,
          width=20).pack(pady=15)

result = tk.Label(root,
                  text="",
                  font=("Arial", 13))

result.pack(pady=10)

root.mainloop()