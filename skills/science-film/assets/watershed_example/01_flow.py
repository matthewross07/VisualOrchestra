#!/usr/bin/env python3
"""Route flow over the 3DEP lidar DEM (dem.f32, made by 00_fetch.sh) and delineate candidate Hubbard Brook experimental watersheds."""
import os, sys, numpy as np, heapq, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
C=os.path.expanduser("~/.cache/hb_film"); RES=4.0; X0,Y1=279500.0,4871500.0
H=np.fromfile(C+"/dem.f32","f4").reshape(2000,2000).astype(float); H=H.reshape(1000,2,1000,2).mean((1,3)); Hr=H.copy(); H=gaussian_filter(H,1.0); assert np.isfinite(H).all()
nr,nc=H.shape; nb=[(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
fl=H.ravel().copy(); seen=np.zeros(nr*nc,bool); rec=-np.ones(nr*nc,int); h=[]
for r in range(nr):
  for c in (range(nc) if r in (0,nr-1) else (0,nc-1)): heapq.heappush(h,(fl[r*nc+c],r*nc+c)); seen[r*nc+c]=True
while h:
  z,i=heapq.heappop(h); r,c=divmod(i,nc)
  for dr,dc in nb:
    rr,cc=r+dr,c+dc
    if 0<=rr<nr and 0<=cc<nc:
      j=rr*nc+cc
      if not seen[j]: seen[j]=True; rec[j]=i; fl[j]=max(fl[j],z+1e-4); heapq.heappush(h,(fl[j],j))
F=fl.reshape(nr,nc); R=rec.reshape(nr,nc).copy(); best=np.zeros((nr,nc)); P=np.pad(F,1,constant_values=np.inf)
for dr,dc in nb:
  S=(F-P[1+dr:1+dr+nr,1+dc:1+dc+nc])/np.hypot(dr,dc); up=S>best; best[up]=S[up]; rr,cc=np.nonzero(up); R[rr,cc]=(rr+dr)*nc+cc+dc
R[0,:]=R[-1,:]=-1; R[:,0]=R[:,-1]=-1; rec=R.ravel(); ords=np.argsort(-fl,kind="stable"); acc=np.ones(nr*nc)
for i in ords:
  if rec[i]>=0: acc[rec[i]]+=acc[i]
A=acc.reshape(nr,nc)*RES*RES/1e4      # ha
np.savez(C+"/flow.npz",rec=rec,acc=A,H=Hr,F=F)
def basin(o):
  m=np.zeros(nr*nc,bool); m[o]=True
  for i in ords[::-1]:
    if rec[i]>=0 and m[rec[i]]: m[i]=True
  return m.reshape(nr,nc)
fig,ax=plt.subplots(figsize=(17,17)); gy,gx=np.gradient(H,RES); ax.imshow(np.clip((-gx*.5-gy*.5+.5),0,1),cmap="gray")
rr,cc=np.nonzero(A>3); ax.scatter(cc,rr,s=np.sqrt(A[rr,cc])*.4,c="dodgerblue",lw=0); cs=ax.contour(H,np.arange(400,900,50),colors="k",linewidths=.4); ax.clabel(cs)
# candidate outlets: area within 12 % of the published value, weir elevation within 15 m, basin top near the published top
for name,ar,e0,e1 in (("W1",11.8,488,747),("W2",15.6,503,716),("W3",42.4,527,732),("W4",36.1,442,747),("W5",21.9,488,762),("W6",13.2,549,792)):
  ok=(abs(A/ar-1)<.10)&(abs(H-e0)<14); best=[]
  for i in np.flatnonzero(ok.ravel()):
    m=basin(i); best.append((abs(H[m].max()-e1)+abs(H.ravel()[i]-e0)+200*abs(A.ravel()[i]/ar-1),i))
    if len(best)>60: break
  for s,i in sorted(best)[:3]:
    m=basin(i); r,c=divmod(i,nc); print(name,round(s,1),(r,c),"area",round(A[r,c],1),"elev",round(H[r,c]),round(H[m].max()),"utm",X0+(c+.5)*RES,Y1-(r+.5)*RES)
  if best: i=min(best)[1]; ax.contour(basin(i),[.5],colors="r",linewidths=1); ax.text(i%nc,i//nc,name,color="yellow",fontsize=14)
plt.tight_layout(); plt.savefig(C+"/look.png",dpi=58)
