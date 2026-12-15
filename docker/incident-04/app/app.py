import os
from http.server import BaseHTTPRequestHandler, HTTPServer

print("Starting Order Management Service...")

region = os.getenv("SERVICE_REGION")

if not region:
    raise RuntimeError("Required configuration SERVICE_REGION is missing")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(
            f"Order Management Service is healthy in {region}\n".encode()
        )

HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
