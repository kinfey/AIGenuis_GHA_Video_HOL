import functools
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request, urlopen
from tools.serve import PreviewHandler, byte_range


class PreviewTests(unittest.TestCase):
    def test_video_ranges_and_invalid_requests(self):
        self.assertEqual(byte_range("bytes=2-5", 10), (2, 5))
        self.assertEqual(byte_range("bytes=7-", 10), (7, 9))
        self.assertEqual(byte_range("bytes=-3", 10), (7, 9))
        for value in ("bytes=11-", "bytes=5-2", "bytes=-0", "bytes=0-1,3-4"):
            with self.assertRaises(ValueError):
                byte_range(value, 10)

    def test_partial_response_contains_only_requested_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "movie.mp4").write_bytes(b"0123456789")
            server = ThreadingHTTPServer(("127.0.0.1", 0),
                functools.partial(PreviewHandler, directory=folder))
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                request = Request(f"http://127.0.0.1:{server.server_port}/movie.mp4",
                                  headers={"Range": "bytes=2-5"})
                with urlopen(request) as response:
                    self.assertEqual(response.status, 206)
                    self.assertEqual(response.headers["Content-Range"], "bytes 2-5/10")
                    self.assertEqual(response.read(), b"2345")
            finally:
                server.shutdown()
                thread.join()
                server.server_close()
