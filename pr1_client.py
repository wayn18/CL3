import socket

# Create client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect(('localhost', 5000))

# Take input from user
num = input("Enter a number: ")

# Send number to server
client_socket.send(num.encode())

# Receive result from server
result = client_socket.recv(1024).decode()

print("Factorial is:", result)

# Close connection
client_socket.close()