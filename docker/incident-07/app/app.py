import socket
from http.server import BaseHTTPRequestHandler, HTTPServer

print("Starting Payment API...", flush=True)
print("Connecting to Redis...", flush=True)

connection = socket.create_connection(("cache", 6379), timeout=5)
connection.close()

print("Redis connection successful!", flush=True)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Payment API is healthy\n")

HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
