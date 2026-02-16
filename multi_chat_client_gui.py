# gui client program 

import socket
import threading
import tkinter as tk

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("10.200.240.182", 5552))
window = tk.Tk()
window.title("Chat Client")
window.geometry("400x400")
name_label = tk.Label(window, text="Enter your name:")
name_label.pack()

name_entry = tk.Entry(window)
name_entry.pack()

def send_name():
    username = name_entry.get()
    if username:
        client.send(username.encode())
        name_label.destroy()
        name_entry.destroy()
        name_button.destroy()

name_button = tk.Button(window, text="Submit", command=send_name)
name_button.pack()
chat_area = tk.Text(window)
chat_area.pack()
entry = tk.Entry(window)
entry.pack()

def send():
    msg = entry.get()
    client.send(msg.encode())
    entry.delete(0, tk.END)
button = tk.Button(window, text="Send", command=send)
button.pack()

def receive():
    while True:
        try:
            msg = client.recv(1024).decode()
            chat_area.insert(tk.END, msg + "\n")
        except:
            break

thread = threading.Thread(target=receive)
thread.start()
window.mainloop()
