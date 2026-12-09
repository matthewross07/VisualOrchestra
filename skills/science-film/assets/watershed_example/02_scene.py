#!/usr/bin/env python3
"""Static scene: Hubbard Brook Watershed 2 (about 16 ha) as a cut-out block at true vertical scale, plus individually placed trees.
Scene units: 1 = 12 m; x east, y up, z south. Writes raw arrays to ~/.cache/hb_film/scene/."""
import os, json, numpy as np
from scipy.ndimage import gaussian_filter, distance_transform_edt, binary_fill_holes, map_coordinates as mc, gaussian_filter1d as gf
C=os.path.expanduser("~/.cache/hb_film"); O=C+"/scene"; os.makedirs(O,exist_ok=True)
U=12.0; OUTLET=(283,483)                                  # routed cell of the W2 weir (4 m grid)
z=np.load(C+"/flow.npz"); A4=z["acc"]; rec=z["rec"]; F=z["F"]; nc=1000; o=OUTLET[0]*nc+OUTLET[1]
ords=np.argsort(F.ravel(),kind="stable"); m=np.zeros(nc*nc,bool); m[o]=True; D=np.full(nc*nc,np.nan); D[o]=0
for i in ords:
    j=rec[i]
    if j>=0 and m[j]: m[i]=True; D[i]=D[j]+4
M4=m.reshape(nc,nc); D=D.reshape(nc,nc); rr,cc=np.nonzero(M4); print("area ha",M4.sum()*16/1e4,"rows",rr.min(),rr.max(),"cols",cc.min(),cc.max())
H2=np.fromfile(C+"/dem.f32","f4").reshape(2000,2000).astype(float)
N=512; r0=int((rr.min()+rr.max())-N//2); c0=int((cc.min()+cc.max())-N//2); CELL=2.0/U
r0=max(r0,0); H=gaussian_filter(H2,.8)[r0:r0+N,c0:c0+N]
ri4,ci4=np.meshgrid((np.arange(N)+r0+.5)/2-.5,(np.arange(N)+c0+.5)/2-.5,indexing="ij")
M=binary_fill_holes(gaussian_filter(mc(M4.astype(float),[ri4,ci4],order=1),5)>.5)
Y=(H-H[M].min())/U
xs=(np.arange(N)-(N-1)/2)*CELL; X,Z=np.meshgrid(xs,xs); cx,cz=X[M].mean(),Z[M].mean(); X-=cx; Z-=cz
gy,gx=np.gradient(Y,CELL); nrm=np.dstack([-gx,np.ones_like(Y),-gy]); nrm/=np.linalg.norm(nrm,axis=2,keepdims=True)
UU,VV=np.meshgrid((np.arange(N)+.5)/N*.5,1-(np.arange(N)+.5)/N)
# ---------------- terrain and walls
idx=np.arange(N*N).reshape(N,N); q=M[:-1,:-1]&M[1:,:-1]&M[:-1,1:]&M[1:,1:]; a,b,c,d=idx[:-1,:-1][q],idx[:-1,1:][q],idx[1:,:-1][q],idx[1:,1:][q]
tri=np.vstack([np.c_[a,c,b],np.c_[b,c,d]]); used=np.unique(tri); remap=-np.ones(N*N,int); remap[used]=np.arange(len(used)); tri=remap[tri]
vert=np.c_[X.ravel(),Y.ravel(),Z.ravel()][used]; nor=nrm.reshape(-1,3)[used]; uv=np.c_[UU.ravel(),VV.ravel()][used]
e=np.vstack([tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]]]); key=lambda p,q:p.astype(np.int64)*10**7+q
be=e[~np.isin(key(e[:,0],e[:,1]),key(e[:,1],e[:,0]))]; nxt=dict(zip(be[:,0],be[:,1])); left=set(nxt); wnv=np.zeros_like(vert); arc=np.zeros(len(vert))
while left:
    v0=left.pop(); L=[v0]; v=nxt[v0]
    while v!=v0 and v in left: left.discard(v); L.append(v); v=nxt[v]
    L=np.array(L); p=gf(vert[L],min(6,len(L)/6),axis=0,mode="wrap"); p[:,1]=gf(vert[L][:,1],1.5,mode="wrap"); vert[L]=p
    tg=gf(np.roll(p,-1,0)-np.roll(p,1,0),8,axis=0,mode="wrap"); n=np.c_[tg[:,2],0*tg[:,0],-tg[:,0]]; wnv[L]=n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9); arc[L]=np.arange(len(L))/len(L)
gm=gaussian_filter(M.astype(float),9); ggy,ggx=np.gradient(gm); onv=np.dstack([-ggx,0*ggx,-ggy]).reshape(-1,3)[used]
TH=7.5                                                    # the block is a slab: its underside follows the hillside, TH units below
Yb=gaussian_filter(Y,26)                                  # smooth underside
K=10; wv=[];wn=[];wuv=[];wt=[]; off=len(vert); ne=len(be); dep=np.linspace(0,1,K+1)**1.4; yb=Yb.ravel()[used]
for f in dep:
    for s in (0,1):
        vi=be[:,s]; p=vert[vi].copy(); top=p[:,1].copy(); bot=np.minimum(yb[vi],top)-TH; p[:,1]=top+(bot-top)*f; w=wnv[vi]
        wv.append(p); wn.append(np.where((np.sum(w*onv[vi],1)<0)[:,None],-w,w)); u=arc[vi].copy(); u2=arc[be[:,0]]; u=np.where(abs(u-u2)>.5,u2,u)
        wuv.append(np.c_[.5*(2+u*40)/N,np.full(ne,1-np.clip(f,.004,.996))])
for k in range(K):
    i=np.arange(ne); p0=off+2*k*ne+i; p1=p0+ne; q0=p1+ne; q1=q0+ne; wt+=[np.c_[p0,q0,p1],np.c_[p1,q0,q1]]
nt0=len(tri); ground_tri=tri.copy(); gv=vert.copy()
vert=np.vstack([vert]+wv); nor=np.vstack([nor]+wn); uv=np.vstack([uv]+wuv); tri=np.vstack([tri]+wt)
# the 44-px atlas strip for walls must not be used by terrain
assert (np.nonzero(M)[1].min()>46),np.nonzero(M)[1].min()
# ---------------- stream network (widened), flow distance, noise
rng=np.random.RandomState(4); ns=lambda s:(lambda g:g/g.std())(gaussian_filter(rng.normal(size=(N,N)),s)); std=lambda f:(f-f[M].mean())/f[M].std()
# main channel: cells draining > 1.6 ha, traced, smoothed as polylines on the 2 m grid
paths=[]; ch=(A4>1.5)&M4; up={}
for i in np.flatnonzero(ch.ravel()): up.setdefault(rec[i],[]).append(i)
heads=[i for i in np.flatnonzero(ch.ravel()) if i not in up]; seen=set(); heads.sort(key=lambda i:-np.nan_to_num(D.ravel()[i]))
for h in heads:
    L=[];i=h
    while True:
        L.append(i)
        if i in seen or i==o: break
        seen.add(i); i=rec[i]
    if len(L)>12 or i==o: paths.append(L)
STR=np.zeros((N,N)); SD=np.full((N,N),-1.0); best=np.full((N,N),9e9); lines=[]
for L in paths:
    r=np.array([i//nc for i in L],float); c_=np.array([i%nc for i in L],float); k=min(3,len(L)/8); r,c_=gf(r,k,mode="nearest"),gf(c_,k,mode="nearest")
    rp,cp=(r+.5)*2-.5-r0,(c_+.5)*2-.5-c0; area=A4.ravel()[L]; dd=D.ravel()[L]; lines.append(np.c_[rp,cp,area,dd])
    for s in range(len(L)-1):
        for t in np.linspace(0,1,5)[:-1]:
            pr,pc=rp[s]+(rp[s+1]-rp[s])*t,cp[s]+(cp[s+1]-cp[s])*t; w=.8+.42*np.sqrt(area[s]); R=8; y0,x0=int(pr),int(pc); sl=(slice(max(y0-R,0),y0+R+1),slice(max(x0-R,0),x0+R+1)); gy_,gx_=np.ogrid[sl[0],sl[1]]; dist=np.hypot(gy_-pr,gx_-pc)
            STR[sl]=np.maximum(STR[sl],np.clip((w-dist)/1.0+.5,0,1)*(.55+.45*np.sqrt(area[s]/17))); u=dist<best[sl]; best[sl][u]=dist[u]; SD[sl][u]=dd[s]
STR*=M; print("streams",[len(p) for p in paths])
orow,ocol=lines[0][-1,:2]; get=lambda f,r,c:float(mc(f,[[r],[c]],order=1)[0]); OUT=[get(X,orow,ocol),get(Y,orow,ocol),get(Z,orow,ocol)]
sdist=distance_transform_edt(STR<.25)*2.0                  # metres from the channel
speck=ns(.9)*.6+ns(3)*.6; patch=ns(16)
# ---------------- trees: one jittered point per ~4.6 m; hardwood crowns, with conifers toward the ridge and along the brook
SP=4.6/U; g=np.arange(-45,45,SP); tx,tz=np.meshgrid(g,g); tx=(tx+rng.uniform(-.42,.42,tx.shape)*SP).ravel(); tz=(tz+rng.uniform(-.42,.42,tz.shape)*SP).ravel()
ci=(tx+cx)/CELL+(N-1)/2; ri=(tz+cz)/CELL+(N-1)/2; ok=(ci>3)&(ci<N-4)&(ri>3)&(ri<N-4); tx,tz,ci,ri=tx[ok],tz[ok],ci[ok],ri[ok]; s=lambda f:mc(f,[ri,ci],order=1)
ok=(s(distance_transform_edt(M)*2.0)>2.4)&(s(sdist)>4.4); tx,tz,ci,ri=tx[ok],tz[ok],ci[ok],ri[ok]
n=len(tx); elev=s(std(H)); con=rng.rand(n)<(.05+.30*(elev>1.1)+.10*(s(sdist)<18)); hgt=np.where(con,rng.uniform(14,21,n),rng.uniform(13,20,n))/U
order=(tx*.5+tz*.866); order=(order-order.min())/np.ptp(order); cut=.80*(1-order)+.20*rng.rand(n)      # cutting sweeps down from the ridge
trees=np.c_[tx,s(Y)-.02,tz,hgt,con.astype(float),cut,rng.rand(n),rng.rand(n),.5+.5*(ci+.5)/N,1-(ri+.5)/N]
def w(nm,a,t="<f4"): np.asarray(a).astype(t).ravel(order="C").tofile(f"{O}/{nm}")
w("vert.f32",vert); w("nor.f32",nor); w("uv.f32",uv); w("tri.i32",tri,"<i4"); w("trees.f32",trees)
for nm,f in dict(STR=STR,SD=SD,speck=speck,patch=patch,sdist=sdist,mask=M.astype(float),Y=Y).items(): w(nm+".f32",f)
ml=[[[float(get(X,r,c)),float(get(Y,r,c)),float(get(Z,r,c)),float(d_)] for r,c,_,d_ in l[::2] if 0<r<N-1 and 0<c<N-1] for l in lines]
json.dump(dict(N=N,nv=len(vert),nt=len(tri),ntree=n,outlet=OUT,cx=float(cx),cz=float(cz),cell=CELL,x=[float(X[M].min()),float(X[M].max())],z=[float(Z[M].min()),float(Z[M].max())],ymax=float(Y[M].max()),lines=ml),open(O+"/scene.json","w"))
print(n,"trees; x",X[M].min(),X[M].max(),"z",Z[M].min(),Z[M].max(),"ymax",Y[M].max(),"outlet",OUT,"elev",H[M].min(),H[M].max(),"mask ha",M.sum()*4/1e4)
