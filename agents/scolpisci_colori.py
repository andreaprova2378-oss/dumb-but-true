import trimesh,numpy as np,fast_simplification as fs,sys
from scipy.spatial import cKDTree
O="/home/claude/dumb-but-true/paper/city/tex/paint/"
def go(f,out,ramp,n=42000,red=True):
    m=trimesh.load(f"{f}.glb",force="mesh",process=False); v=np.asarray(m.vertices)[:,[1,2,0]]; c=np.asarray(m.visual.vertex_colors)[:,:3]/255.; fa=np.asarray(m.faces)
    cc=trimesh.Trimesh(v,fa,process=False).split(only_watertight=False); b=max(cc,key=lambda q:len(q.faces)); v2,f2=fs.simplify(b.vertices.astype("f4"),b.faces.astype("i4"),max(0,1-n/len(b.faces)))
    t=trimesh.Trimesh(v2,f2,process=True); trimesh.smoothing.filter_taubin(t,iterations=4)
    if trimesh.Trimesh(v,fa,process=False).volume<0 or t.volume<0: t.invert()
    _,i=cKDTree(v).query(t.vertices,k=3); k=c[i].mean(1); l=k.mean(1); lo,hi=np.percentile(l,[6,92]); u=np.clip((l-lo)/(hi-lo),0,1); R=np.array(ramp,float)/255; x=np.linspace(0,1,len(R)); g=np.stack([np.interp(u,x,R[:,j]) for j in range(3)],1)
    if red: q=((k[:,0]-k[:,1])>.10)[:,None]; g=np.where(q,np.array([.62,.10,.10])*(.5+u[:,None]),g)
    b0=t.bounds; t.apply_translation([-(b0[0][0]+b0[1][0])/2,-b0[0][1],-(b0[0][2]+b0[1][2])/2]); t.apply_scale(1/(b0[1][1]-b0[0][1]))
    t.visual=trimesh.visual.ColorVisuals(t,vertex_colors=(np.c_[np.clip(g,0,1),np.ones(len(g))]*255).astype("uint8")); t.export(O+out+".glb"); print(out,len(t.vertices),t.bounds.round(2).tolist())
gold=[(70,34,22),(168,92,24),(240,172,44),(255,226,130)]
go("q_dt_4","m_dragon",gold,60000,False); go("q_toad_2","m_toad",[(16,44,44),(46,104,84),(104,168,112),(196,224,160)],red=False); go("q_cart_3","m_cart",[(54,30,26),(132,82,48),(206,150,84),(255,222,120)],red=False)
