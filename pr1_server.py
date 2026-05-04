import socket

# Function to calculate factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Create server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to localhost and port
server_socket.bind(('localhost', 5000))

# Listen for connections
server_socket.listen(1)

print("Server is waiting for connection...")

# Accept connection
conn, addr = server_socket.accept()
print("Connected to:", addr)

# Receive data from client
data = conn.recv(1024).decode()
num = int(data)

print("Received number:", num)

# Calculate factorial
result = factorial(num)

# Send result back to client
conn.send(str(result).encode())

# Close connection
conn.close()