#!/usr/bin/env python3
"""Compose the watershed-ecosystem film: sonicray frames + rain / vapour / stream / groundwater particles + the budget.
  python3 04_compose.py stills FRAMEDIR out.png t1 t2 ...   |   python3 04_compose.py video FRAMEDIR out.mp4 FPS"""
import os, sys, json, subprocess, time, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
import timeline as TL
from timeline import T, YEARS, ramp, ss, sm, bump
from grade import load, grade, aces, BG
C=os.path.expanduser("~/.cache/hb_film"); SC=json.load(open(C+"/scene/scene.json")); N=SC["N"]; W,H=1920,1080
TXT=(234,240,250); SOFT=(190,200,218); MUTED=(140,155,181); AXIS=(70,84,112)
RAIN=(188,208,238); RIV=(60,154,240); SKY=(79,176,106); GW=(128,136,160); SOL=(224,120,42)        # rain, streamflow, evaporation, groundwater, and what the water carries
font=lambda s,w="m":ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc",s,index=dict(b=0,d=2,m=5,r=7)[w])
Yg=np.fromfile(C+"/scene/Y.f32","<f4").reshape(N,N); Mk=np.fromfile(C+"/scene/mask.f32","<f4").reshape(N,N)>.5
mr,mc=np.nonzero(Mk); PX=(mc-(N-1)/2)*SC["cell"]-SC["cx"]; PZ=(mr-(N-1)/2)*SC["cell"]-SC["cz"]; PY=Yg[mr,mc]; OUT=np.array(SC["outlet"]); LINES=[np.array(l) for l in SC["lines"]]
d_=LINES[0][-1,:3]-LINES[0][-6,:3]; d_[1]=0; FLOW=d_/np.linalg.norm(d_); SIDE=np.array([-FLOW[2],0,FLOW[0]])
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def background(t):
    cx=960-330*TL.camera(t)[3]; r=np.exp(-(((xx-cx)/900)**2+((yy-520)/560)**2)*1.6)[...,None]; return BG.astype(np.float32)+r*np.array([.022,.036,.060],np.float32)
def hashu(i,k,s): v=np.sin(i*127.1+k*311.7+s*74.7)*43758.5453; return v-np.floor(v)
def splat(buf,xy,amp,sig):
    r=int(np.ceil(3*sig)); ok=(xy[:,0]>r)&(xy[:,0]<W-r-1)&(xy[:,1]>r)&(xy[:,1]<H-r-1)&(amp>1e-3); xy,amp=xy[ok],amp[ok]
    if len(xy)==0: return
    o=np.arange(-r,r+1); ix=np.floor(xy).astype(int); f=xy-ix; gx=np.exp(-((o[None]-f[:,:1])/sig)**2/2); gy=np.exp(-((o[None]-f[:,1:])/sig)**2/2)
    np.add.at(buf,((ix[:,1,None]+o[None])[:,:,None],(ix[:,0,None]+o[None])[:,None,:]),gy[:,:,None]*gx[:,None,:]*amp[:,None,None])
def ground(i,k,s): j=(hashu(i,k,s)*len(PX)).astype(int); return PX[j],PY[j],PZ[j]
def focus(t):                                                # while one term is being discussed, the others step back
    e=bump(t,T["x0"],T["g0"],.6); g=bump(t,T["g0"],T["ca"]-.4,.6); return dict(P=1-.7*max(e,g),Q=1-.6*max(e,g),E=(1+.7*e)*(1-.6*g),G=1+.8*g)
def particles(t):
    b={k:np.zeros((H,W),np.float32) for k in "PEQGS"}; c=TL.clock(t); fo=focus(t); sol=ramp(t,T["solute"],T["solute"]+2); pr=lambda p:TL.project(p,t)
    # rain; after 1963 some drops visibly carry something
    n=900; i=np.arange(n); per=.95; ph=c/per+hashu(i,0,1); k=np.floor(ph); f=ph-k; x,y,z=ground(i,k,2); vis=hashu(i,k,3)<.62*ramp(t,T["P"],T["P"]+1.4); carry=hashu(i,k,11)<.13*sol
    x,y,z,f,ca=x[vis],y[vis],z[vis],f[vis],carry[vis]; hh=y+1.2+24*(1-f); a=.62*ss(f/.3)
    for q in range(12): splat(b["P"],pr(np.stack([x,hh+q*.11,z],1)),a*.5*(1-.06*q)*fo["P"],.85)
    p=pr(np.stack([x,hh,z],1)[ca]); splat(b["S"],p,a[ca]*.95*fo["P"],2.3); splat(b["S"],p,a[ca]*.10*fo["P"],7)
    # vapour: rises clean
    n=620; i=np.arange(n)+5000; per=4.2; ph=c/per+hashu(i,0,4); k=np.floor(ph); f=ph-k; x,y,z=ground(i,k,5); vis=hashu(i,k,6)<.75*ramp(t,T["ET"],T["ET"]+1.4)*TL.ET(t); x,y,z,f,i=x[vis],y[vis],z[vis],f[vis],i[vis]
    a=ss((f-.06)/.25)*(1-ss((f-.45)/.55))*fo["E"]
    for q in range(4):
        fq=np.maximum(f-.016*q,0); xy=pr(np.stack([x+.5*np.sin(fq*5+i),y+1.4+13*fq**1.15,z+.5*np.cos(fq*4+i*1.7)],1)); splat(b["E"],xy,a*.34*(1-q/4.5),2.1-.2*q)
        if q==0: splat(b["E"],xy,a*.07,6.5)
    # stream: pours over the weir
    n=2200; i=np.arange(n)+9000; per=1.0; ph=c/per+hashu(i,0,7); k=np.floor(ph); f=ph-k; vis=hashu(i,k,8)<ramp(t,T["Q"],T["Q"]+1)*(.52*TL.Q(t)); f,i,k=f[vis],i[vis],k[vis]; u=hashu(i,k,9)+hashu(i,k,10)-1; s=f*per
    p=OUT+FLOW*((.0+2.4*s)[:,None])+SIDE*((u*(.42+.25*(TL.Q(t)-1))*(1+.5*s))[:,None]); p[:,1]=OUT[1]+.2-7.0*s**2; a=.5*ss(f/.06)*(1-ss((f-.5)/.5))*fo["Q"]; car=hashu(i,k,12)<min(.85,.42*TL.solute(t))
    xy=pr(p); splat(b["Q"],xy[~car],a[~car]*.17,1.0); splat(b["Q"],xy[~car],a[~car]*.012,7); splat(b["S"],xy[car],a[car]*.60,1.5); splat(b["S"],xy[car],a[car]*.030,7)
    # beads of solute riding the brook
    lv=TL.solute(t)
    for li,L in enumerate(LINES):
        n=90; i=np.arange(n)+200*li; sp=7.0; f=(c/sp+hashu(i,0,13))%1; s=f*(len(L)-1); j=np.minimum(s.astype(int),len(L)-2); w=(s-j)[:,None]; p=L[j,:3]*(1-w)+L[j+1,:3]*w; p[:,1]+=.15; on=hashu(i,0,14)<.34*lv; a=ss(f/.1)*on*fo["Q"]; xy=pr(p); splat(b["S"],xy,a*.65,1.7); splat(b["S"],xy,a*.06,6)
    # solute leaving the rock: beads rise out of the bedrock face toward the soil
    rk=TL.rock(t)
    if rk>.01:
        n=420; i=np.arange(n)+20000; per=3.2; ph=t/per+hashu(i,0,15); k=np.floor(ph); f=ph-k; x,y,z=ground(i,k,16); p=np.stack([x,y-5.5*(1-f)**1.2,z],1); a=rk*ss(f/.2)*(1-ss((f-.75)/.25)); xy=pr(p); splat(b["S"],xy,a*.55,1.7); splat(b["S"],xy,a*.05,7)
    # deep groundwater: a slow, faint drip out of the bottom
    n=70; i=np.arange(n)+30000; per=3.6; ph=c/per+hashu(i,0,17); k=np.floor(ph); f=ph-k; x,y,z=ground(i,k,18); on=ramp(t,T["G"],T["G"]+1.2)*(1-ramp(t,T["g0"]+.9,T["g0"]+1.9)); a=on*ss(f/.15)*(1-ss((f-.5)/.5))*fo["G"]
    for q in range(8): splat(b["G"],pr(np.stack([x,y-8.5-6.5*f+q*.10,z],1)),a*.33*(1-q/9),1.2)
    return b
# ------------------------------------------------------------------ drawing helpers
SSF=3; OX,OY=1120,90; PW,PH=W-OX,980
class Canvas:
    def __init__(s,img): s.img=img
    def mask(s): m=Image.new("L",(PW*SSF,PH*SSF),0); return m,ImageDraw.Draw(m)
    def put(s,m,col,a=1.0): c=np.asarray(m.resize((PW,PH),Image.BOX),np.float32)/255*a; r=s.img[OY:OY+PH,OX:OX+PW]; r+=(np.array(col,np.float32)/255-r)*c[...,None]
    def bar(s,x0,y0,x1,y1,col,a=1.0,r=4):
        if a<=0 or x1-x0<.4: return
        m,d=s.mask(); d.rounded_rectangle([(x0-OX)*SSF,(y0-OY)*SSF,(x1-OX)*SSF-1,(y1-OY)*SSF-1],radius=min(r*SSF,(x1-x0)*SSF/2),fill=255); s.put(m,col,a)
    def dashes(s,pts,col,wd=3,a=1.0,on=10,off=7):
        if a<=0: return
        m,d=s.mask()
        for (x0,y0),(x1,y1) in zip(pts[:-1],pts[1:]):
            L=np.hypot(x1-x0,y1-y0); u=0
            while u<L-.5: v=min(u+on,L); d.line([((x0+(x1-x0)*q/L-OX)*SSF,(y0+(y1-y0)*q/L-OY)*SSF) for q in (u,v)],fill=255,width=int(wd*SSF)); u+=on+off
        s.put(m,col,a)
    def ring(s,x,y,r,col,a): 
        if a<=0: return
        m,d=s.mask(); d.ellipse([(x-r-OX)*SSF,(y-r-OY)*SSF,(x+r-OX)*SSF,(y+r-OY)*SSF],fill=255); s.put(m,col,a)
def text(img,x,y,s,f,col,a=1.0,anchor="la"):
    if a<=0.01: return
    bb=f.getbbox(s,anchor=anchor); x0,y0=int(x+bb[0])-2,int(y+bb[1])-2; w,h=bb[2]-bb[0]+6,bb[3]-bb[1]+6; m=Image.new("L",(w,h),0); ImageDraw.Draw(m).text((x-x0,y-y0),s,font=f,fill=255,anchor=anchor); c=np.asarray(m,np.float32)/255*a
    r=img[max(y0,0):y0+h,max(x0,0):x0+w]; r+=(np.array(col,np.float32)/255-r)*c[:r.shape[0],:r.shape[1],None]
def csub(img,x,y,pre,sub,f,fs,col,a,anchor="m"):                # "x C" with a subscript
    w=f.getlength(pre+"C")+fs.getlength(sub)+2; x0=x-w/2 if anchor=="m" else x; text(img,x0,y,pre+"C",f,col,a,"ls"); text(img,x0+f.getlength(pre+"C")+2,y+fs.size*.28,sub,fs,col,a,"ls"); return x0+w
F_EQ,F_OP,F_C,F_W,F_S,F_YR,F_PL,F_N,F_TAG,F_BIG=font(92,"d"),font(60,"r"),font(50,"d"),font(23,"d"),font(21,"m"),font(74,"d"),font(30,"d"),font(40,"d"),font(17,"m"),font(40,"d")
COLS=dict(P=1250,Q=1428,ET=1606,G=1786); BASE=258
def equation(img,cv,t):
    end=ramp(t,T["end"]-.6,T["end"]); dE=ramp(t,T["x0"]+1.5,T["x0"]+2.4); dG=ramp(t,T["g0"]+1.0,T["g0"]+1.9); nx=ramp(t,T["ca"]-.5,T["ca"]+.2); up=1-end
    for k,w,st,col,meas in (("P","rain and snow","measured",RAIN,1),("Q","streamflow","measured",RIV,1),("ET","evaporation","estimated",SKY,0),("G","deep groundwater","estimated",GW,0)):
        x=COLS[k]; a=ramp(t,T[k]+.2,T[k]+1.0)*up; dim=dict(ET=dE,G=dG).get(k,0); a*=1-.86*dim
        text(img,x,BASE,k,F_EQ,TXT,a,"ms"); g=ramp(t,T[k]+.4,T[k]+1.2); hw=52
        if meas: cv.bar(x-hw,BASE+20,x-hw+2*hw*g,BASE+26,col,a,3)
        elif g>.02: cv.dashes([(x-hw,BASE+23),(x-hw+2*hw*g,BASE+23)],col,5,a,12,9)
        text(img,x,BASE+64,w,F_W,TXT,a,"ms"); text(img,x,BASE+94,st,F_S,MUTED,a,"ms")
    for x,s,t0,dim in ((1340,"=",T["G"]+.7,0 if t<T["ca"] else -1),(1512,"+",T["G"]+.7,dE),(1702,"+",T["G"]+.7,dG)): text(img,x,BASE-4,s,F_OP,MUTED,ramp(t,t0+.2,t0+1)*up*((1-.86*dim) if dim>=0 else 1-ramp(t,T["ca"]+2.2,T["ca"]+2.6)),"ms")
    text(img,1340,BASE-4,"≠",font(66,"d"),SOL,ramp(t,T["ca"]+2.5,T["ca"]+3.0)*up,"ms")
    # 1963: every water term is multiplied by what the water carries
    yb=BASE+164
    for k,t0 in (("P",T["xC"]),("Q",T["xC"]+.5),("ET",T["x0"]+.3),("G",T["g0"]+.2)):
        a=ramp(t,t0,t0+.6)*up*(1-.86*dict(ET=dE,G=dG).get(k,0))
        if k in "PQ": csub(img,COLS[k],yb,"× ",k,F_C,font(28,"d"),SOL,a)
        else: text(img,COLS[k],yb,"× 0" if k=="ET" else "≈ 0",F_C,TXT,a,"ms")
    a=ramp(t,T["xC"]+.9,T["xC"]+1.6)*(1-ramp(t,T["ca"]-.9,T["ca"]-.3)); y=512
    text(img,1190,y,"flux  =  water  ×  concentration",F_BIG,TXT,a,"ls")
    a1=bump(t,T["x0"]+.4,T["g0"]+.1,.5); a2=bump(t,T["g0"]+.3,T["ca"]-.3,.5); text(img,1190,y+50,"Vapor leaves its salts behind.",F_PL,SOFT,a1,"ls"); text(img,1190,y+50,"Tight bedrock: almost nothing leaks.",F_PL,SOFT,a2,"ls")
XL,BH=1262,42
def ledger(img,cv,t):
    # 1. water: in equals out, and evaporation is whatever is left over
    a=ramp(t,T["ledger"],T["ledger"]+.6)*(1-ramp(t,T["xC"]+.3,T["xC"]+.9)); g=sm((t-T["ledger"])/1.0); h=sm((t-T["ledger"]-.7)/1.0); F=560; y1,y2=470,542
    if a>0:
        text(img,XL-18,y1+BH/2,"in",F_PL,SOFT,a,"rm"); text(img,XL-18,y2+BH/2,"out",F_PL,SOFT,a,"rm"); cv.bar(XL,y1,XL+F*g,y1+BH,RAIN,a); cv.bar(XL,y2,XL+F*.6*min(1,h/.6),y2+BH,RIV,a)
        e=ramp(h,.6,1)*a; x0,x1=XL+F*.6+5,XL+F; cv.bar(x0,y2,x1,y2+BH,SKY,.22*e); cv.dashes([(x0,y2+1),(x1,y2+1),(x1,y2+BH-1),(x0,y2+BH-1),(x0,y2+1)],SKY,2.5,e)
        text(img,XL,y2+BH+32,"stream 60%",F_W,SOFT,e,"ls"); text(img,x0,y2+BH+32,"the rest 40%",F_W,SOFT,e,"ls")
    # 2. calcium: in does not equal out, and the difference is the ecosystem
    a=ramp(t,T["ca"],T["ca"]+.6)*(1-ramp(t,T["no3"]-.9,T["no3"]-.3)); u=66.0; y1,y2=578,660
    if a>0:
        text(img,XL-72,536,"Calcium",F_BIG,TXT,a,"ls"); text(img,XL+100,536,"kg per hectare, 1963–64",F_W,MUTED,a,"ls"); text(img,XL-18,y1+BH/2,"in",F_PL,SOFT,a,"rm"); text(img,XL-18,y2+BH/2,"out",F_PL,SOFT,a,"rm")
        g=sm((t-T["ca"]-.3)/1.1); h=sm((t-T["ca"]-1.7)/1.6); k=ramp(t,T["gap"],T["gap"]+.8)*a; cv.bar(XL,y1,XL+3*u*g,y1+BH,SOL,a); text(img,XL+3*u*g+14+(5*u+2)*0,y1+BH/2+1,f"{3.0*g:.1f}",F_N,TXT,a*ramp(g,.05,.2)*(1-k/max(a,1e-6)),"lm")
        text(img,XL+3*u-12,y1+BH/2+1,"3.0",F_W,(12,14,20),k,"rm"); cv.bar(XL,y2,XL+8*u*h,y2+BH,SOL,a); text(img,XL+8*u*h+14,y2+BH/2+1,f"{8.0*h:.1f}",F_N,TXT,a*ramp(h,.05,.2),"lm")
        x0,x1=XL+3*u+5,XL+8*u; cv.bar(x0,y1,x1,y1+BH,SOL,.20*k); cv.dashes([(x0,y1+1),(x1,y1+1),(x1,y1+BH-1),(x0,y1+BH-1),(x0,y1+1)],SOL,2.5,k); text(img,(x0+x1)/2,y1+BH/2+1,"5.0 from rock and soil",F_W,TXT,k,"mm")
    # 3. nitrate after the forest is cut
    a=ramp(t,T["no3"],T["no3"]+.6)*(1-ramp(t,T["end"]-.7,T["end"]-.1)); u=12.4
    if a>0:
        X=XL+22; text(img,XL-72,536,"Nitrate",F_BIG,TXT,a,"ls"); text(img,XL+92,536,"concentration in the stream, first year",F_W,MUTED,a,"ls"); text(img,X-18,y1+BH/2,"uncut",F_W,SOFT,a,"rm"); text(img,X-18,y2+BH/2,"cut",F_W,SOFT,a,"rm")
        g=ramp(t,T["no3"]+.3,T["no3"]+.8); h=sm((t-T["no3"]-1.0)/2.6); cv.bar(X,y1,X+u*g,y1+BH,SOL,a,3); text(img,X+u+14,y1+BH/2+1,"1×",F_N,TXT,a*g,"lm"); cv.bar(X,y2,X+u*41*h,y2+BH,SOL,a); text(img,X+u*41*h+12,y2+BH/2+1,f"{max(1,round(41*h))}×",F_N,TXT,a*ramp(h,.02,.06),"lm")
    # 4. the idea
    a=ramp(t,T["end"],T["end"]+.8)
    if a>0:
        f1,f2=font(88,"d"),font(88,"r"); y=430; b=ramp(t,T["end"]+.9,T["end"]+1.7); c=ramp(t,T["end"]+1.9,T["end"]+2.7); x=1190
        def term(x,v,col):
            x1=x; text(img,x1,y,v,f1,TXT,a,"ls"); x1+=f1.getlength(v)+16; text(img,x1,y,"×",f2,MUTED,a,"ls"); x1+=f2.getlength("×")+14; x1=csub(img,x1,y,"",v,f1,font(44,"d"),SOL,a,"l"); cv.bar(x,y+34,x1,y+40,col,a,3); return x1
        x1=term(x,"Q",RIV); text(img,x,y+82,"what leaves",F_PL,SOFT,a,"ls"); text(img,x1+30,y,"–",f2,MUTED,a,"ls"); x2=x1+30+f2.getlength("–")+30; term(x2,"P",RAIN); text(img,x2,y+82,"what arrives",F_PL,SOFT,a,"ls")
        text(img,1190,y+200,"= what the ecosystem",font(46,"d"),TXT,b,"ls"); text(img,1235,y+258,"loses or keeps",font(46,"d"),TXT,b,"ls")
def years(img,cv,t):
    out=1-ramp(t,T["end"]-.7,T["end"]-.1); vis=[k for k,y in enumerate(YEARS) if t>=y[0]]
    if not vis or out<=0: return
    k=vis[-1]; t0,yr,pl=YEARS[k]; u=ss((t-t0)/.55); prev=int(YEARS[k-1][1]) if k else int(yr); val=int(round(prev+(int(yr)-prev)*u)); a=ramp(t,YEARS[0][0],YEARS[0][0]+.5)*out
    text(img,1190,880,str(val),F_YR,SOL if k>=5 and u>.98 else TXT,a,"ls"); nxt=YEARS[k+1][0] if k+1<len(YEARS) else 99
    hide=1-ramp(t,T["ca"]-1.2,T["ca"]-.4) if k==5 else 1
    text(img,1190,926,pl,F_PL,SOFT,a*ramp(t,t0+.15,t0+.55)*(1-ramp(t,nxt-.2,nxt))*hide,"ls")
    if k==5: text(img,1190,926,"Bormann, Likens, Johnson, Pierce",F_PL,SOFT,a*ramp(t,T["ca"]-.3,T["ca"]+.4)*(1-ramp(t,nxt-.2,nxt)),"ls")
    for q in range(len(YEARS)):
        if q<=k: cv.ring(1198+26*q,958,6,SOL if q>=5 else RAIN,a*ramp(t,YEARS[q][0],YEARS[q][0]+.4))
        else: cv.ring(1198+26*q,958,3,AXIS,a)
def labels(img,t):
    f=font(26,"d"); a=bump(t,T["P"]+.9,T["ET"]+1.2,.6); p=TL.project(np.array([[-9.0,16.8,-12.0]]),t)[0]
    def tag(p,dx,dy,s,a):
        if a<=.01: return
        m=Image.new("L",(W,H),0); d=ImageDraw.Draw(m); d.line([p[0],p[1],p[0]+dx,p[1]+dy],fill=200,width=2); d.ellipse([p[0]-6,p[1]-6,p[0]+6,p[1]+6],fill=255); c=np.asarray(m,np.float32)/255*a; img[:]=img+(np.array(TXT,np.float32)/255-img)*c[...,None]; text(img,p[0]+dx+(10 if dx>0 else -10),p[1]+dy,s,f,TXT,a,"lm" if dx>0 else "rm")
    tag(p,-70,-150,"rain gauge",a); a=bump(t,T["Q"]+.9,T["G"]+1.2,.6); p=TL.project(OUT[None],t)[0]; tag(p,-110,70,"weir",a)
    s="Watershed 2, Hubbard Brook, New Hampshire  ·  16 ha  ·  real terrain, true vertical scale"; text(img,W-40,H-30,s,F_TAG,(112,126,152),ramp(t,1,2.2),"rs")
def compose(a,t):
    lin,m,st,em=grade(a); rv=ramp(t,T["Q"]-.2,T["Q"]+1.0); st=st*(.35+.65*rv)*(1+1.0*np.exp(-((t-T["Q"]-1.0)/.9)**2)); img=aces(lin)**(1/2.2); lum=img@np.array([.3,.59,.11],np.float32); img=lum[...,None]+(img-lum[...,None])*.92
    img=img+background(t)*(1-m); half=lambda f:f.reshape(H//2,2,W//2,2).mean((1,3)); up=lambda f:np.asarray(Image.fromarray(f.astype(np.float32)).resize((W,H),Image.BILINEAR))
    g=half(st); img+=up(gaussian_filter(g,3)*.40+gaussian_filter(g,11)*.35)[...,None]*np.array([.10,.45,1.0],np.float32)
    if em.max()>.01: g=half(np.minimum(em,1.0)); img+=up(gaussian_filter(g,3)*.40+gaussian_filter(g,12)*.45)[...,None]*np.array([1.0,.42,.08],np.float32)*.8
    b=particles(t)
    for k,c in dict(P=(.50,.63,.78),E=(.24,.66,.35),Q=(.17,.46,.75),G=(.40,.50,.72)).items(): img+=b[k][...,None]*np.array(c,np.float32)
    s=1-np.exp(-b["S"]*1.5); img=img*(1-.75*s[...,None])+s[...,None]*np.array([1.0,.56,.20],np.float32)
    img=np.clip(img,0,1).astype(np.float32); cv=Canvas(img); labels(img,t); equation(img,cv,t); ledger(img,cv,t); years(img,cv,t)
    img=BG+(img-BG)*ramp(t,0,1.1)*(1-ramp(t,*T["fade"])); return np.clip(img*255+np.random.RandomState(int(t*1000)%99991).rand(H,W,1)-.5,0,255).round().astype(np.uint8)
def job(x): k,t,d=x; return compose(load(f"{d}/f{k:05d}.u16",W,H),t)
def vjob(x):
    k,t,d=x; fn=f"{d}/f{k:05d}.u16"; t0=time.time()
    while not os.path.exists(fn):
        time.sleep(.2)
        if time.time()-t0>1800: raise RuntimeError("frame never arrived: "+fn)
    o=compose(load(fn,W,H),t); os.remove(fn); return o
if __name__=="__main__":
    mode,d,out=sys.argv[1:4]; d=os.path.expanduser(d); out=os.path.expanduser(out)
    if mode=="stills":
        ts=[float(x) for x in sys.argv[4:]]
        with Pool(8) as p: ims=p.map(job,[(k,t,d) for k,t in enumerate(ts)])
        if len(ims)==1: Image.fromarray(ims[0]).save(out)
        else: Image.fromarray(np.vstack([np.hstack([np.asarray(Image.fromarray(i).resize((960,540),Image.LANCZOS)) for i in ims[q:q+2]]) for q in range(0,len(ims)//2*2,2)])).save(out)
    else:
        fps=int(sys.argv[4]); n=int(TL.TOTAL*fps)
        ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv","-c:v","libx264","-preset","medium","-crf","16","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv","-movflags","+faststart",out],stdin=subprocess.PIPE)
        with Pool(7) as p:
            for k,im in enumerate(p.imap(vjob,[(k,k/fps,d) for k in range(n)],chunksize=1)):
                ff.stdin.write(im.tobytes())
                if k%100==0: print(k,n,flush=True)
        ff.stdin.close(); ff.wait()
