import socket
import threading
import tkinter as tk

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client.connect(("10.200.240.182", 5552))
except ConnectionRefusedError:
    print("Cannot connect. Server is not running.")
    exit()
running = True
window = tk.Tk()
window.geometry("800x800")
name_label = tk.Label(window, text="Enter your name:")
name_label.pack()
name_entry = tk.Entry(window)
name_entry.pack()

def submit_name():
    username = name_entry.get()
    if username:
        client.send(username.encode())
        window.title("Client - " + username)
        name_label.destroy()
        name_entry.destroy()
        name_button.destroy()
        start_chat()
name_button = tk.Button(window, text="Submit", command=submit_name)
name_button.pack()

def start_chat():
    global chat_area, entry, send_button
    chat_area = tk.Text(window)
    chat_area.pack()
    entry = tk.Entry(window)
    entry.pack()
    send_button = tk.Button(window, text="Send", command=send)
    send_button.pack()
    threading.Thread(target=receive).start()

def send():
    global running
    message = entry.get()
    entry.delete(0, tk.END)
    if message.lower() == "exit":
        running = False
        chat_area.insert(tk.END, "You disconnected from the server.\n")
        client.close()
        return
    try:
        client.send(message.encode())
    except:
        chat_area.insert(tk.END, "Connection to server lost.\n")

def receive():
    global running
    while running:
        try:
            message = client.recv(1024)
            if not message:
                chat_area.insert(tk.END, "Connection to server lost.\n")
                break
            chat_area.insert(tk.END, message.decode() + "\n")
        except:
            chat_area.insert(tk.END, "Connection to server lost.\n")
            break

window.mainloop()
