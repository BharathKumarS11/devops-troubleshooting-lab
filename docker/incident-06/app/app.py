import socket
from http.server import BaseHTTPRequestHandler, HTTPServer

print("Starting Order API...", flush=True)

print("Connecting to PostgreSQL at database:5432...", flush=True)

connection = socket.create_connection(("database", 5432), timeout=3)
connection.close()

print("Database connection successful!", flush=True)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Order API is healthy\n")

HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
