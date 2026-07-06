"""
Serves the current folder with COOP/COEP headers so onnxruntime-web can use
the multi-threaded WASM build (cross-origin isolation requirement).

Usage:
    python serve.py
Then open:
    http://localhost:8000/phone-detection.html
"""
import http.server
import socketserver

PORT = 8000

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        super().end_headers()

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving at http://localhost:{PORT}  (Ctrl+C to stop)")
    httpd.serve_forever()
