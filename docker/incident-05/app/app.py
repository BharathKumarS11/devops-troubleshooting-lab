from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Customer Profile Service is healthy\n")

server = HTTPServer(("0.0.0.0", 5000), Handler)

print("Starting Customer Profile Service on port 5000...", flush=True)

server.serve_forever()
