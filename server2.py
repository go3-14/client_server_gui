import socket
import threading
import tkinter as tk
from tkinter.scrolledtext import ScrolledText

HOST = "127.0.0.1"
PORT = 5000


class ServerGUI:
    def __init__(self):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((HOST, PORT))
        self.server.listen(1)

        self.client = None

        self.root = tk.Tk()
        self.root.title("Server")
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

        threading.Thread(target=self.accept_client, daemon=True).start()

        self.root.mainloop()

    def add_message(self, sender, msg):
        self.chat.config(state="normal")
        self.chat.insert(tk.END, f"{sender}: {msg}\n")
        self.chat.config(state="disabled")
        self.chat.yview(tk.END)

    def accept_client(self):
        self.root.after(0, self.add_message, "System", "Waiting for client...")
        self.client, addr = self.server.accept()
        self.root.after(0, self.add_message, "System", f"Connected to {addr}")

        threading.Thread(target=self.receive_messages, daemon=True).start()

    def receive_messages(self):
        while True:
            try:
                message = self.client.recv(1024).decode()

                if not message:
                    break

                self.root.after(0, self.add_message, "Client", message)

            except:
                break

        self.root.after(0, self.add_message, "System", "Client disconnected.")

    def send_message(self, event=None):

        if self.client is None:
            return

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
            if self.client:
                self.client.close()
            self.server.close()
        except:
            pass

        self.root.destroy()


ServerGUI()