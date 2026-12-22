"""Measure OUR film against Rick: light, shadow, colour, contrast. usage: python3 agents/misura.py film.mp4 [more.mp4]  (Rick reference in agents/RICK_MISURE.md)"""
import cv2, numpy as np, glob, subprocess, sys, os
def frames(p, n=20):
    c=cv2.VideoCapture(p); N=int(c.get(7)); out=[]
    for i in np.linspace(N*0.04,N*0.96,n).astype(int):
        c.set(1,i); ok,f=c.read()
        if ok: out.append(cv2.resize(f,(360,640),interpolation=cv2.INTER_AREA))
    return out
def m(fs):
    r=[]
    for f in fs:
        L=cv2.cvtColor(f,cv2.COLOR_BGR2LAB)[...,0].astype(float)/2.55; h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); S=h[...,1]/2.55
        t=[L[:213].mean(),L[213:427].mean(),L[427:].mean()]
        r.append([L.mean(),(L<35).mean()*100,(L>92).mean()*100,S.mean(),L.std(),*t,np.percentile(L,5),np.percentile(L,95)])
    return np.array(r)
H="luce ombra%% bruciato%% colore contrasto alto centro basso p5 p95".replace('%%','%').split()
print(' '*26+' '.join(f'{x:>9}' for x in H)); print(f"{'RICK (6 video)':26}"+' '.join(f'{v:9.1f}' for v in (49.6,32.6,4.5,46.5,20.3,52.5,54.4,41.8,17.7,81.9)))
for p in sys.argv[1:]: print(f"{os.path.basename(p)[:25]:26}"+' '.join(f'{v:9.1f}' for v in m(frames(p)).mean(0)))
