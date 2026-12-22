"""Compare the SOUND of films/voices with Rick: energy per band (dB, relative to 300-1000 Hz), loudness range, stereo width.
usage: python3 agents/misura_audio.py film.mp4 voice.mp3 ..."""
import subprocess, sys, os, numpy as np
from scipy.signal import welch
B = [(60,120),(120,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,6000),(6000,8000),(8000,12000),(12000,16000)]
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-f","f32le","-ac","2","-ar","48000","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
def row(p):
    a=load(p); m=a.mean(1); s=(a[:,0]-a[:,1])/2; f,P=welch(m,48000,nperseg=8192); e=lambda lo,hi:P[(f>=lo)&(f<hi)].sum(); ref=e(300,1000)
    h=2400; r=20*np.log10(np.sqrt((m[:len(m)//h*h].reshape(-1,h)**2).mean(1))+1e-6)
    return [10*np.log10(e(*b)/ref+1e-12) for b in B]+[np.percentile(r,90)-np.percentile(r,10),20*np.log10(np.abs(m).max()/np.sqrt((m**2).mean())),20*np.log10(s.std()/m.std()+1e-6)]
if __name__=="__main__":
    print(" "*24+" ".join(f"{(str(a) if a<1000 else str(a//1000)+'k'):>6}" for a,_ in B)+"   dinam cresta stereo")
    R=[]
    for p in sys.argv[1:]: v=row(p); R.append(v); print(f"{p[-23:]:24}"+" ".join(f"{x:6.1f}" for x in v))
    if len(R)>1: print(f"{'MEDIA':24}"+" ".join(f"{x:6.1f}" for x in np.mean(R,0)))
