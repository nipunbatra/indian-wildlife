"""Pack archived web mixes without duplicating their H.264 samples.

A table identifies each shared video packet in the main cut, followed by
all remaining MP4 bytes, including container headers and the alternate AAC.
The browser reconstructs exactly the file validated at release time.
"""
from pathlib import Path
import json
import struct
import subprocess


def video(path):
    command = ['ffprobe', '-v', 'error', '-select_streams', 'v:0',
               '-show_entries', 'packet=pos,size', '-of', 'json', str(path)]
    for packet in json.loads(subprocess.check_output(command))['packets']:
        yield int(packet['pos']), int(packet['size'])


def pack(main, alternate, target):
    source = main.read_bytes()
    result = alternate.read_bytes()
    blocks = []
    literal = bytearray()
    last = 0
    for (start, size), (at, length) in zip(video(main), video(alternate), strict=True):
        if at < last or source[start:start+size] != result[at:at+length]:
            raise ValueError(f'Non-matching video sample at {at} in {alternate}')
        blocks.append(struct.pack('<III', at-last, start, size))
        literal.extend(result[last:at])
        last = at+length
    literal.extend(result[last:])
    assert blocks and len(literal) < len(result)/10
    target.write_bytes(struct.pack('<II',len(blocks),len(result))+b''.join(blocks)+literal)
    print(target, len(blocks), 'samples,', target.stat().st_size, 'bytes')


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    for folder in ('', 'ii', 'iii', 'iv', 'v', 'vi', 'vii'):
        media = root / 'docs/media' / folder
        alt = root / 'archive/media' / folder / 'dawn.mp4'
        pack(media / 'first-light.mp4', alt, media / 'dawn.bin')
