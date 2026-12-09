import numpy as np
BG=np.array([7,11,20])/255.0
def load(fn,W,H): return (np.fromfile(fn,"<u2").reshape(H,W,9).astype(np.float32)/32767)**2*4
def aces(x): return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
SUN=np.array([1.0,.91,.78],np.float32)*1.35; SKY=np.array([.54,.64,.82],np.float32)*.55
def grade(a):
    """nine-channel frame -> lit colour (linear), coverage mask, stream, solute. The stream turns from blue to orange with what it carries."""
    st,em=a[...,7],np.minimum(a[...,8],1.2); k=np.clip(em*1.6,0,.96)
    lin=(a[...,0:3]*SKY+a[...,3:6]*SUN)*(1-.94*np.clip(em*2,0,1))[...,None]+(st*(1-k))[...,None]*np.array([.05,.33,.90],np.float32)*.85+em[...,None]*np.array([1.15,.33,.03],np.float32)
    return lin,a[...,6:7],st*(1-k),em
