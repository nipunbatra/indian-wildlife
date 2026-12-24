"""Assemble a 24 fps master from 8 fps Cycles frames without interpolating across cuts.

Usage: python art/film.py path/to/frames output.mp4
Expects shot0001.jpg, shot0004.jpg, ... shot0766.jpg. Start during rendering if desired.
"""
import sys, subprocess, time
from pathlib import Path
import numpy as np
import cv2
cv2.setNumThreads(8)
path=Path(sys.argv[1])
score=Path(__file__).resolve().parents[1]/'docs/media/ripples.mp3'
def load(n):
    f=path/('shot%04d.jpg'%n)
    for _ in range(900):
        if f.exists() and f.stat().st_size:
            with f.open('rb') as r:
                r.seek(-2,2)
                if r.read()==b'\xff\xd9':
                    img=cv2.imread(str(f))
                    if img is not None:return img
        time.sleep(1)
    raise TimeoutError(f)
def small(img):
    return cv2.cvtColor(cv2.resize(img,(1440,810),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
def flow(a,b):
    # Dense inverse search at half resolution, with spatial smoothing for film grain.
    method=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    method.setFinestScale(0)
    v=method.calc(a,b,None)
    return cv2.resize(cv2.GaussianBlur(v,(7,7),1.4)*float(w/a.shape[1]),(w,h))
def warp(im,d,t):
    return cv2.remap(im,cv2.addWeighted(grid,1,d,-t,0),None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
a=load(1)
h,w=a.shape[:2]
assert (w,h)==(3840,2160)
grid=np.indices((h,w),np.float32)[::-1].transpose(1,2,0).copy()
enc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-i',str(score),'-map','0:v','-map','1:a','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,fade=in:d=0.65,fade=out:st=30.8:d=1.2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','12','-preset','fast','-crf','15','-c:a','aac','-b:a','256k','-movflags','+faststart','-t','32',sys.argv[2]],stdin=subprocess.PIPE)
try:
    for n in range(1,769,3):
        b=load(n+3) if n<766 else a
        enc.stdin.write(a)
        if n+3 in [121,265,385,529,769]:
            enc.stdin.write(a);enc.stdin.write(a)
        else:
            ga,gb=small(a),small(b)
            forward,back=flow(ga,gb),flow(gb,ga)
            for t in [1/3,2/3]:
                im=cv2.addWeighted(warp(a,forward,t),1-t,warp(b,back,1-t),t,0)
                enc.stdin.write(im)
        a=b
        if n%24==1:print(f'{n:04d} / 0768',flush=True)
finally:
    enc.stdin.close()
    if enc.wait():raise RuntimeError('ffmpeg failed')
