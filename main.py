import http.server
import socketserver
import os
import shutil

PORT = int(os.environ.get("PORT", 8080))

# Serve tiktok_gifting.html as index.html
if os.path.exists("tiktok_gifting.html") and not os.path.exists("index.html"):
    shutil.copy("tiktok_gifting.html", "index.html")

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    print(f"Serving on port {PORT}")
    httpd.serve_forever()
