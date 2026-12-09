"""One source of truth for the film's timing: what the watershed is doing and where the camera is at every moment. The renderer and the compositor both read it."""
import numpy as np, sys, os
TOTAL=58.5
def sm(x): x=np.clip(x,0,1); return x*x*x*(x*(6*x-15)+10)
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def ramp(t,a,b): return ss((t-a)/(b-a))
def bump(t,a,b,e=.6): return ramp(t,a,a+e)*(1-ramp(t,b-e,b))
T=dict(move=(1.2,3.6), P=2.6, Q=4.9, ET=7.4, G=9.8, ledger=12.0, solute=21.4, xC=23.9, x0=27.2, g0=29.8, ca=32.2, gap=36.2,
       cut=(42.2,45.2), no3=45.0, end=50.6, grow=(50.8,57.0), fade=(57.2,58.4))
YEARS=[(13.4,"1674","the Seine, France"),(15.3,"1903","Emmental, Switzerland"),(16.7,"1910","Wagon Wheel Gap, Colorado"),(18.1,"1934","Coweeta, North Carolina"),(19.5,"1955","Hubbard Brook, New Hampshire"),
       (21.4,"1963","What is the water carrying?"),(41.4,"1965","Cut the forest. Watch the stream.")]
def front(t): return -.06+1.12*np.clip((t-T["cut"][0])/(T["cut"][1]-T["cut"][0]),0,1)          # cutting sweeps down from the ridge
def regrow(t): return sm((t-T["grow"][0])/(T["grow"][1]-T["grow"][0]))
def cleared(t): return sm((t-T["cut"][0])/(T["cut"][1]-T["cut"][0]))*(1-.75*regrow(t))
def ET(t): return 1-.62*cleared(t)
def Q(t): return 1+.39*cleared(t)
def solute(t): return ramp(t,T["solute"],T["solute"]+2)*(.45+.25*bump(t,T["ca"],T["cut"][0],1)+2.3*sm((t-T["cut"][0]-.8)/4)*(1-.8*regrow(t)))
def rock(t): return bump(t,T["gap"],T["cut"][0]-.2,1.4)
_g=np.arange(0,TOTAL+1,.01); _rate=1-.62*np.array([bump(x,T["solute"]-.3,T["ca"]+1,1.2) for x in _g]); _clk=np.cumsum(_rate)*.01
def clock(t): return float(np.interp(t,_g,_clk))           # particles run in slow motion while we look at what they carry
def camera(t):
    return np.radians(22+14*t/TOTAL),np.radians(30.0),136-8*sm(t/10),sm((t-T["move"][0])/(T["move"][1]-T["move"][0]))
def frame(t,sc=None):
    az,el,dist,sh=camera(t); f=np.array([-np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]); right=np.array([np.cos(az),0,np.sin(az)]); up=np.cross(right,-f)
    at=np.array([-2.0,6.5,3.0])+right*((17.5+2.2*t/TOTAL)*sh)+up*(1.0-2.2*t/TOTAL)
    return at+f*dist,at,right,up,-f
FOV=27.0
def project(p,t,sc=None,W=1920,H=1080):
    fr,at,r,u,f=frame(t); d=p-fr; z=d@f; k=np.tan(np.radians(FOV)/2)
    return np.stack([(d@r/(z*k*W/H)*.5+.5)*W,(.5-d@u/(z*k)*.5)*H],-1)
if __name__=="__main__":
    ts=np.arange(int(TOTAL*int(sys.argv[2])))/int(sys.argv[2]) if sys.argv[1]=="fps" else np.array([float(x) for x in sys.argv[2:]])
    rows=[]
    for k,t in enumerate(ts):
        fr,at,_,_,_=frame(t); rows.append([k,t,clock(t),front(t),regrow(t),Q(t),solute(t),rock(t),*fr,*at])
    np.savetxt(os.path.expanduser("~/.cache/hb_film/frames.csv"),rows,delimiter=",",header="k,t,clk,front,grow,q,sol,rock,fx,fy,fz,ax,ay,az",comments="",fmt="%.6f"); print(len(rows),"frames")
