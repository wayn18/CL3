import xmlrpc.client

# Connect to server
client = xmlrpc.client.ServerProxy("http://localhost:8000/")

# Take input
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# Call remote method
result = client.concat(str1, str2)

print("Concatenated String:", result)