"""Pipe a native 24 fps Cycles sequence to FFmpeg without synthesizing frames.

Run with Python 3 and FFmpeg. It is safe to start assembly during rendering.
"""
import argparse
import subprocess
import time
from pathlib import Path

MEDIA = Path(__file__).resolve().parents[1] / 'docs/media'


def frame_bytes(path):
    for _ in range(1200):
        if path.exists() and path.stat().st_size >= 2:
            data = path.read_bytes()
            if data.endswith(b'\xff\xd9'):
                return data
        time.sleep(1)
    raise TimeoutError(f'Waiting for Blender to finish {path}')


def encode(frames, output):
    command = [
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-f', 'image2pipe', '-framerate', '24', '-vcodec', 'mjpeg', '-i', '-',
        '-i', str(MEDIA / 'iii/marsh.mp3'), '-i', str(MEDIA / 'first-light.mp3'),
        '-filter_complex', '[2:a]volume=0.32[bed];[1:a][bed]amix=inputs=2:duration=first:normalize=0[mix]',
        '-map', '0:v', '-map', '[mix]',
        '-vf', 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,'
               'format=yuv420p,fade=in:d=0.5,fade=out:st=30.8:d=1.2',
        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
        '-c:v', 'libx264', '-threads', '10', '-preset', 'fast', '-crf', '15',
        '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', '32', str(output)
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        try:
            for number in range(1,769):
                encoder.stdin.write(frame_bytes(frames / f'shot{number:04}.jpg'))
                if number % 24 == 0:
                    print(f'Assembled {number} / 768', flush=True)
        finally:
            encoder.stdin.close()
    if encoder.returncode:
        raise RuntimeError('Master export failed')


def web_copies(master, target):
    target.mkdir(parents=True, exist_ok=True)
    main = target / 'first-light.mp4'
    base = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y']
    subprocess.run(base + [
        '-i', str(master), '-vf', 'scale=1920:1080:flags=lanczos', '-c:v', 'libx264',
        '-crf', '20.75', '-preset', 'slow', '-c:a', 'copy', '-movflags', '+faststart', str(main)
    ], check=True)
    subprocess.run(base + [
        '-i', str(main), '-i', str(MEDIA / 'iii/marsh.mp3'),
        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
        '-movflags', '+faststart', '-t', '32', str(target / 'dawn.mp4')
    ], check=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('frames', type=Path)
    cli.add_argument('master', type=Path)
    cli.add_argument('--web', type=Path)
    args = cli.parse_args()
    encode(args.frames, args.master)
    if args.web:
        web_copies(args.master, args.web)
