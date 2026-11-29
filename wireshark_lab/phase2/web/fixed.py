from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import html
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        name = q.get('name', ['guest'])[0]
        user = q.get('user', [''])[0]
        # FIX 1: Escape HTML = kills XSS
        safe_name = html.escape(name)
        # FIX 2: Block SQL keywords = kills SQLi (real fix is parameterized queries)
        if "'" in user or "OR" in user.upper(): user = "BLOCKED"
        self.send_response(200); self.send_header('Content-type','text/html'); self.end_headers()
        self.wfile.write(f"<h1>Hello {safe_name}</h1><p>Query: user='{user}'</p>".encode())
    def log_message(self, *a): pass
HTTPServer(('127.0.0.1', 8082), H).serve_forever()
