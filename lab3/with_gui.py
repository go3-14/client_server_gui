import ftplib
import tkinter as tk
from tkinter import filedialog, simpledialog

class SimpleFTPGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple FTP Client (GUI)")
        self.ftp = ftplib.FTP()
        
        # Credentials Section
        tk.Label(root, text="Host:").grid(row=0, column=0, padx=5, pady=5)
        self.host_entry = tk.Entry(root)
        self.host_entry.insert(0, "localhost") # Pre-filled for your convenience
        self.host_entry.grid(row=0, column=1)
        
        tk.Label(root, text="User:").grid(row=1, column=0, padx=5, pady=5)
        self.user_entry = tk.Entry(root)
        self.user_entry.insert(0, "user") # Pre-filled for your convenience
        self.user_entry.grid(row=1, column=1)
        
        tk.Label(root, text="Pass:").grid(row=2, column=0, padx=5, pady=5)
        self.pass_entry = tk.Entry(root, show="*")
        self.pass_entry.insert(0, "user") # Pre-filled for your convenience
        self.pass_entry.grid(row=2, column=1)
        
        tk.Button(root, text="1. Connect", command=self.connect, width=20, bg="lightblue").grid(row=3, column=0, columnspan=2, pady=10)
        
        # Operations Section
        tk.Button(root, text="2. List Files", command=self.list_files, width=20).grid(row=4, column=0, columnspan=2, pady=2)
        tk.Button(root, text="3. Upload File", command=self.upload_file, width=20).grid(row=5, column=0, columnspan=2, pady=2)
        tk.Button(root, text="4. Download File", command=self.download_file, width=20).grid(row=6, column=0, columnspan=2, pady=2)
        
        # Output Log Window
        tk.Label(root, text="Server Output:").grid(row=7, column=0, columnspan=2)
        self.log = tk.Text(root, height=10, width=50)
        self.log.grid(row=8, column=0, columnspan=2, padx=10, pady=10)

    def log_msg(self, msg):
        """Helper to print messages to the text box"""
        self.log.insert(tk.END, msg + "\n")
        self.log.see(tk.END)

    def connect(self):
        try:
            self.ftp.connect(self.host_entry.get(), 21)
            self.ftp.login(self.user_entry.get(), self.pass_entry.get())
            self.log_msg("Connected successfully!")
        except Exception as e:
            self.log_msg(f"Connection error: {e}")

    def list_files(self):
        self.log_msg("--- Server Directory Listing ---")
        try:
            self.ftp.retrlines('LIST', self.log_msg)
        except Exception as e:
            self.log_msg(f"Error listing files: {e}")

    def upload_file(self):
        # 1. Ask for local source path (opens a file picker)
        local_path = filedialog.askopenfilename(title="Select File to Upload")
        if not local_path: return
        
        # 2. Ask for remote destination name
        remote_name = simpledialog.askstring("Upload", "Enter destination name for server (e.g., pacman_upload.jpg):")
        if not remote_name: return
        
        try:
            with open(local_path, 'rb') as file:
                self.ftp.storbinary(f'STOR {remote_name}', file)
            self.log_msg(f"Successfully uploaded: {remote_name}")
        except Exception as e:
            self.log_msg(f"Upload error: {e}")

    def download_file(self):
        # 1. Ask for remote source name
        remote_name = simpledialog.askstring("Download", "Enter remote file name to download:")
        if not remote_name: return
        
        # 2. Ask for local destination path (opens a "Save As" window)
        local_path = filedialog.asksaveasfilename(title="Save As...", initialfile=remote_name)
        if not local_path: return
        
        try:
            with open(local_path, 'wb') as file:
                self.ftp.retrbinary(f'RETR {remote_name}', file.write)
            self.log_msg(f"Successfully downloaded to: {local_path}")
        except Exception as e:
            self.log_msg(f"Download error: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleFTPGUI(root)
    root.mainloop()