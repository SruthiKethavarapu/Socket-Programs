# client program for broadcast where the clients are handled when the serve is down

import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect(("10.200.240.182", 5552))
except ConnectionRefusedError:
    print("Cannot connect. Server is not running.")
    exit()

username = input("Enter your name: ")
client.send(username.encode())
running = True 

def receive():
    global running
    while running:
        try:
            message = client.recv(1024)
            if not message:
                if running:
                    print("Connection to server lost.")
                break
            print(message.decode())
        except:
            if running:
                print("Connection to server lost.")
            break

def send():
    global running
    while running:
        message = input()
        if message.lower() == "exit":
            running = False
            print("You disconnected from the server.")
            client.close()
            break
        try:
            client.send(message.encode())
        except:
            break

threading.Thread(target=receive).start()
threading.Thread(target=send).start()
