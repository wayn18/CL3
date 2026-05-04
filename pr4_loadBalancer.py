import random

# Define servers
servers = ["Server_1", "Server_2", "Server_3"]

# Simulate client requests
requests = [101, 102, 103, 104, 105, 106]

print("Servers:", servers)
print("Requests:", requests)

# -------------------------------
# 1. Round Robin Algorithm
# -------------------------------
print("\n--- Round Robin ---")

rr_result = {}
index = 0

for req in requests:
    server = servers[index]
    rr_result[req] = server
    print(f"Request {req} -> {server}")
    
    index = (index + 1) % len(servers)

# -------------------------------
# 2. Hashing Algorithm
# -------------------------------
print("\n--- Hashing ---")

hash_result = {}

for req in requests:
    hashed_value = hash(req)  # Python hash function
    server_index = hashed_value % len(servers)
    server = servers[server_index]
    
    hash_result[req] = server
    print(f"Request {req} -> {server} (Hash: {hashed_value})")

# -------------------------------
# 3. Random Allocation (Optional)
# -------------------------------
print("\n--- Random Allocation ---")

random_result = {}

for req in requests:
    server = random.choice(servers)
    random_result[req] = server
    print(f"Request {req} -> {server}")