import socket
import threading
import tkinter as tk
from tkinter.scrolledtext import ScrolledText
from tkinter import messagebox

HOST = "127.0.0.1"
PORT = 5000


class ClientGUI:
    def __init__(self):

        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        try:
            self.client.connect((HOST, PORT))
        except Exception as e:
            messagebox.showerror("Connection Error", str(e))
            return

        self.root = tk.Tk()
        self.root.title("Client")
        self.root.geometry("600x500")

        self.chat = ScrolledText(self.root, state="disabled", font=("Arial", 11))
        self.chat.pack(fill="both", expand=True, padx=10, pady=10)

        bottom = tk.Frame(self.root)
        bottom.pack(fill="x", padx=10, pady=10)

        self.entry = tk.Entry(bottom, font=("Arial", 12))
        self.entry.pack(side="left", fill="x", expand=True)

        self.send_btn = tk.Button(bottom, text="Send", command=self.send_message)
        self.send_btn.pack(side="left", padx=5)

        self.entry.bind("<Return>", self.send_message)

        self.root.protocol("WM_DELETE_WINDOW", self.close)

        threading.Thread(target=self.receive_messages, daemon=True).start()

        self.root.mainloop()

    def add_message(self, sender, msg):
        self.chat.config(state="normal")
        self.chat.insert(tk.END, f"{sender}: {msg}\n")
        self.chat.config(state="disabled")
        self.chat.yview(tk.END)

    def receive_messages(self):

        while True:

            try:
                message = self.client.recv(1024).decode()

                if not message:
                    break

                self.root.after(0, self.add_message, "Server", message)

            except:
                break

        self.root.after(0, self.add_message, "System", "Server disconnected.")

    def send_message(self, event=None):

        message = self.entry.get().strip()

        if not message:
            return

        try:
            self.client.send(message.encode())
            self.add_message("You", message)
        except:
            self.add_message("System", "Unable to send.")

        self.entry.delete(0, tk.END)

    def close(self):
        try:
            self.client.close()
        except:
            pass

        self.root.destroy()


ClientGUI()