from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        name = q.get('name', ['guest'])[0]
        user = q.get('user', [''])[0]
        self.send_response(200); self.send_header('Content-type','text/html'); self.end_headers()
        # VULN 1: Reflects input without escaping = XSS
        # VULN 2: Fake SQL query with input = SQLi demo
        self.wfile.write(f"<h1>Hello {name}</h1><p>Fake query: SELECT * FROM users WHERE user='{user}'</p>".encode())
    def log_message(self, *a): pass
HTTPServer(('127.0.0.1', 8081), H).serve_forever()
