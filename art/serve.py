"""Preview the gallery locally with byte ranges for MP4 chapter seeks."""
import argparse
import re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / 'docs'


class Gallery(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SITE), **kwargs)

    def do_GET(self):
        path = Path(self.translate_path(self.path))
        # Browsers request individual ranges to jump around in a film.
        match = re.fullmatch(r'bytes=(\d+)-(\d*)', self.headers.get('Range', ''))
        if not match or path.suffix != '.mp4' or not path.is_file():
            return super().do_GET()
        length = path.stat().st_size
        start = int(match[1])
        end = min(int(match[2]) if match[2] else length-1, length-1)
        if start > end:
            self.send_response(416)
            self.send_header('Content-Range', f'bytes */{length}')
            self.end_headers()
            return
        self.send_response(206)
        self.send_header('Content-Type', 'video/mp4')
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Range', f'bytes {start}-{end}/{length}')
        self.send_header('Content-Length', str(end-start+1))
        self.end_headers()
        with path.open('rb') as stream:
            stream.seek(start)
            left = end-start+1
            while left:
                block = stream.read(min(left, 65536))
                if not block:
                    break
                try:
                    self.wfile.write(block)
                except (BrokenPipeError, ConnectionResetError):
                    break  # The viewer closed or jumped to another shot.
                left -= len(block)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8000)
    args = parser.parse_args()
    with ThreadingHTTPServer(('127.0.0.1', args.port), Gallery) as server:
        print(f'Gallery at http://127.0.0.1:{args.port}/', flush=True)
        server.serve_forever()
