# from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8080
CLICKS = 0


def build_html(status: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8" />
  <title>Ishlaydigan Python Sayt</title>
  <style>
    body {{
      font-family: Arial, sans-serif;
      background: #0f172a;
      color: #f8fafc;
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
      margin: 0;
    }}
    .card {{
      background: #1e293b;
      border: 1px solid #334155;
      border-radius: 12px;
      padding: 28px;
      width: 380px;
      text-align: center;
    }}
    .count {{
      font-size: 42px;
      font-weight: bold;
      color: #38bdf8;
      margin: 16px 0;
    }}
    a.btn {{
      display: inline-block;
      padding: 10px 18px;
      margin: 4px;
      border-radius: 8px;
      text-decoration: none;
      font-weight: bold;
      color: #0f172a;
      background: #38bdf8;
    }}
    a.reset {{
      background: #cbd5e1;
    }}
    p.msg {{
      color: #cbd5e1;
      font-size: 14px;
    }}
  </style>
</head>
<body>
  <div class="card">
    <h2>Python Server</h2>
    <div class="count">{CLICKS}</div>
    <p class="msg">{status}</p>
    <a class="btn" href="/?action=inc">+1 Oshirish</a>
    <a class="btn reset" href="/?action=reset">Nollash</a>
  </div>
</body>
</html>
"""


class SaytHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global CLICKS
        query = parse_qs(urlparse(self.path).query)
        action = query.get("action", [""])[0]

        if action == "inc":
            CLICKS += 1
            msg = "Hisoblagich 1 taga oshirildi."
        elif action == "reset":
            CLICKS = 0
            msg = "Hisoblagich 0 ga tushirildi."
        else:
            msg = "Server tayyor. Tugmani bosing."

        data = build_html(msg).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), SaytHandler)
    print(f"Sayt ishga tushdi: http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer to'xtatildi.")
    finally:
      server.server_close()