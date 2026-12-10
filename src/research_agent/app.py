"""A dependency-free HTTP shell for testing image build and deployment."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os

class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/healthz":
            body = {"status": "ok", "agent": "research-agent"}
            status = 200
        elif self.path == "/":
            body = {
                "name": "Research Agent",
                "message": "The application is running. No model API is required.",
            }
            status = 200
        else:
            body = {"error": "not found"}
            status = 404

        payload = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format: str, *args: object) -> None:
        print("%s - %s" % (self.address_string(), format % args))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    print(f"Research Agent listening on 0.0.0.0:{port}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
