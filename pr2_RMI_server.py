from xmlrpc.server import SimpleXMLRPCServer

# Function to concatenate strings
def concat_strings(a, b):
    return a + b

# Create server
server = SimpleXMLRPCServer(("localhost", 8000))

print("Server is running on port 8000...")

# Register function
server.register_function(concat_strings, "concat")

# Keep server running
server.serve_forever()