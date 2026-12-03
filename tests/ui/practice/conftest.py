from collections.abc import Iterator
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

import pytest


ASSET_DIRECTORY = Path(__file__).parent / "assets"


class QuietPracticeHandler(SimpleHTTPRequestHandler):
    """Serve local practice assets without writing request logs."""

    def log_message(self, format: str, *args: object) -> None:
        pass


@pytest.fixture
def practice_server_url() -> Iterator[str]:
    """Serve practice HTML on an available loopback port and cleanly stop it."""
    handler = partial(QuietPracticeHandler, directory=str(ASSET_DIRECTORY))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server.daemon_threads = True
    thread = Thread(target=server.serve_forever, name="practice-http-server")
    thread.start()
    host, port = server.server_address

    try:
        yield f"http://{host}:{port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)
        if thread.is_alive():
            raise RuntimeError("Practice HTTP server did not stop cleanly")
