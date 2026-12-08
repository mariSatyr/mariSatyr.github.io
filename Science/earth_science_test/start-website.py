"""Start Earth Explorer using only Python 3's standard library."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Timer
import webbrowser

folder = Path(__file__).resolve().parent / "website"
url = "http://localhost:8000"
handler = partial(SimpleHTTPRequestHandler, directory=str(folder))
try:
    with ThreadingHTTPServer(("127.0.0.1", 8000), handler) as server:
        print("Earth Explorer: " + url)
        print("Keep this window open. Press Ctrl+C to stop.")
        Timer(1, lambda: webbrowser.open(url)).start()
        server.serve_forever()
except KeyboardInterrupt:
    print("\nWebsite stopped.")
except OSError as error:
    print("Could not start the website:", error)
    input("Press Enter to close.")
