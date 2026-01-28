import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, simpledialog, messagebox

class ChatClient:
    def __init__(self, master):
        self.master = master
        self.master.title("Chat App (Docker Server)")
        self.master.geometry("400x450")

        self.server_ip = simpledialog.askstring("Server IP", "Enter server IP (default 127.0.0.1):") or "127.0.0.1"
        self.name = simpledialog.askstring("Name", "Enter your name:")

        self.text_area = scrolledtext.ScrolledText(master, state='disabled', width=45, height=20)
        self.text_area.pack(padx=10, pady=10)

        self.entry = tk.Entry(master, width=30)
        self.entry.pack(side=tk.LEFT, padx=(10,0), pady=(0,10))
        self.entry.bind("<Return>", self.send_message)

        self.send_button = tk.Button(master, text="Send", command=self.send_message)
        self.send_button.pack(side=tk.LEFT, padx=10, pady=(0,10))

        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            self.sock.connect((self.server_ip, 5000))
            self.text_area.config(state='normal')
            self.text_area.insert(tk.END, f"Connected as {self.name}\n")
            self.text_area.config(state='disabled')
        except:
            messagebox.showerror("Connection Error", "Unable to connect to the server.")
            master.destroy()
            return

        thread = threading.Thread(target=self.receive_messages, daemon=True)
        thread.start()

    def send_message(self, event=None):
        msg = f"{self.name}: {self.entry.get()}"
        self.sock.send(msg.encode('utf-8'))
        self.entry.delete(0, tk.END)

    def receive_messages(self):
        while True:
            try:
                msg = self.sock.recv(1024).decode('utf-8')
                self.text_area.config(state='normal')
                self.text_area.insert(tk.END, msg + "\n")
                self.text_area.yview(tk.END)
                self.text_area.config(state='disabled')
            except:
                break

root = tk.Tk()
ChatClient(root)
root.mainloop()

