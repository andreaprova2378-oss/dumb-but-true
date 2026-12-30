# Turns a painted picture of ONE object (agents/dipingi.py, plain light background) into a real 3D sculpture, free, 30 s each on this machine.
# Setup: git clone https://github.com/VAST-AI-Research/TripoSR (MIT) to /home/claude/work/3d/TripoSR; apply agents/scolpisci.patch there (git apply).
# Then scolpisci_colori.py = colour ramp, 42,000 faces, paper/city/tex/paint/m_<name>.glb for sculpt() in paper/paint.js
import sys,torch,numpy as np,time
sys.path.insert(0,"/home/claude/work/3d/TripoSR")
from PIL import Image
from scipy import ndimage as N
from tsr.system import TSR
m=TSR.from_pretrained("stabilityai/TripoSR",config_name="config.yaml",weight_name="model.ckpt"); m.renderer.set_chunk_size(4096); m.eval()
def cut(f):
    x=np.asarray(Image.open(f).convert("RGB")).astype(float); e=np.concatenate([x[:12].reshape(-1,3),x[:,:12].reshape(-1,3),x[:,-12:].reshape(-1,3)]); s=x.max(2)-x.min(2); g=N.gaussian_filter(np.abs(x-np.median(e,0)).max(2),1); fg=(s>38)|(g>75); fg=N.binary_closing(fg,iterations=4); fg=N.binary_opening(N.binary_fill_holes(fg),iterations=3); l,n=N.label(fg); fg=l==np.argmax(N.sum(fg,l,range(1,n+1)))+1; a=N.gaussian_filter(fg.astype(float),1)[...,None]
    y,z=np.where(fg); c=(x*a+127.5*(1-a))[y.min():y.max()+1,z.min():z.max()+1]; S=int(max(c.shape[:2])/.85); o=np.full((S,S,3),127.5); i=(S-c.shape[0])//2; j=(S-c.shape[1])//2; o[i:i+c.shape[0],j:j+c.shape[1]]=c; return Image.fromarray(o.astype("uint8")).resize((512,512))
for f in sys.argv[1:]:
    t=time.time(); im=cut(f"/home/claude/work/gen/{f}.png"); im.save(f"/home/claude/work/3d/{f}_in.png")
    with torch.no_grad(): sc=m([im],device="cpu"); me=m.extract_mesh(sc,True,resolution=224)[0]
    me.export(f"/home/claude/work/3d/{f}.glb"); print(f,len(me.vertices),len(me.faces),me.bounds.round(2).tolist(),round(time.time()-t),flush=True)
