import numpy as np, base64, io
from PIL import Image, ImageFilter
N=512; rng=np.random.default_rng(21)
def fnoise(beta, seed):
    r=np.random.default_rng(seed); f=np.fft.fftfreq(N)[:,None]**2+np.fft.fftfreq(N)[None,:]**2; f[0,0]=1
    sp=(r.normal(size=(N,N))+1j*r.normal(size=(N,N)))/f**(beta/2); sp[0,0]=0
    a=np.real(np.fft.ifft2(sp)); a-=a.min(); return a/a.max()
def blur(a,r):
    f=np.fft.fftfreq(N); g=np.exp(-2*(np.pi*r)**2*(f[:,None]**2+f[None,:]**2)); return np.real(np.fft.ifft2(np.fft.fft2(a)*g))
yy,xx=np.mgrid[0:N,0:N]
# ---------- ROCK: stacked sedimentary slabs (red-brown / olive / dark teal) with ledges, cracks, blocks, lichen, barnacles
warp=fnoise(2.8,31)*10-5; wy=((yy+warp*1.6)%N)
th=[]; tot=0
while tot<N: t=int(rng.integers(14,46)); th.append(t); tot+=t
th[-1]-=tot-N; edges=np.cumsum([0]+th)
pal=[(.46,.17,.15),(.38,.14,.13),(.33,.27,.2),(.24,.3,.26),(.2,.27,.27),(.3,.2,.16),(.16,.2,.2)]
col=np.zeros((N,N,3)); shade=np.zeros((N,N))
nz=fnoise(1.8,32); nz2=fnoise(1.1,33)
for b in range(len(th)):
    y0,y1=edges[b],edges[b+1]; m=(wy>=y0)&(wy<y1); c=np.array(pal[rng.integers(0,len(pal))])*rng.uniform(.8,1.2)
    t=np.clip((wy-y0)/max(1,y1-y0),0,1)
    s=1.12-.6*t**1.5          # lit top lip, shadowed underside
    s=s-.35*np.exp(-((1-t)*(y1-y0))**2/8)  # dark crevice at bottom
    col[m]=c; shade[m]=s[m]
# vertical fractures -> blocks of slightly different tone
bl=np.zeros((N,N))
for b in range(len(th)):
    y0,y1=edges[b],edges[b+1]; x=0
    while x<N:
        w=int(rng.integers(60,200)); bl[y0:y1,x:x+w]=rng.uniform(.85,1.15); x+=w
col=col*bl[...,None]*(.75+.5*nz)[...,None]*(.85+.3*nz2)[...,None]
crack=np.zeros((N,N))
for _ in range(14):
    x=rng.integers(0,N); y=rng.integers(0,N); ln=rng.integers(30,120)
    for k in range(ln): crack[(y+k)%N,int(x+np.sin(k*.3+x)*3)%N]=1
crack=blur(crack,.9)*3; col*= (1-np.clip(crack,0,.8))[...,None]
col*=np.clip(shade,.25,1.25)[...,None]
# lichen / algae & barnacle specks, red encrusting patches
lich=np.clip((fnoise(2.2,34)-.62)*4,0,1)*np.clip(shade,0,1); col=col*(1-.6*lich[...,None])+np.array([.1,.27,.1])*(.6*lich[...,None])
sp=(rng.random((N,N))>.9993).astype(float); sp=np.clip(blur(sp,.9)*14,0,1); col+=sp[...,None]*np.array([.7,.7,.62])*.55
col*=1.15
col+=rng.normal(0,.01,(N,N,1))
rock=Image.fromarray((np.clip(col,0,1)*255).astype('uint8'))
# ---------- DARK KNOBBY ROCK variant blended in (ref 2): blobby volcanic bumps
h=fnoise(2.4,41); h2=fnoise(1.6,42); kn=np.clip(blur(h,1.2)+.5*blur(h2,.8),0,None); kn=(kn-kn.min())/(kn.max()-kn.min())
gy,gx=np.gradient(blur(kn,2.0)); lit=np.clip(.75-(gx*-1+gy*-1)*N*.12,.3,1.3)
kc=np.array([.12,.2,.19])*(.5+kn[...,None]*1.2)*lit[...,None]
kc+=np.clip((fnoise(2,43)-.7)*3,0,1)[...,None]*np.array([.05,.2,.1])*.6
knob=Image.fromarray((np.clip(kc*1.4,0,1)*255).astype('uint8'))
# ---------- FISH SKIN: olive back, ridged lateral lines, fine scales, orange mottling, pale speckle
rid=np.sin(2*np.pi*(30*xx/N+ 1.6*fnoise(3,51) + .15*fnoise(1.5,52)))*.5+.5
sc=np.zeros((N,N)); 
cell=16; 
for cy in range(0,N,cell):
    for cx in range(0,N,cell):
        ox=cx+(cell//2 if (cy//cell)%2 else 0); r=np.hypot((xx-ox-cell/2+.5),(yy-cy-cell/2)*1.2)
        sc=np.maximum(sc,np.clip(1.1-r/(cell*.62),0,1)) if False else sc
dx=(xx%cell)-cell/2+(((yy//cell)%2)*cell/2); dy=(yy%cell)-cell/2; scales=np.clip(1-np.hypot(dx%cell-cell/2,dy*1.3)/(cell*.55),0,1)
mott=fnoise(2.2,53); orange=np.clip((mott-.5)*3,0,1)
base=np.array([.3,.32,.17])*(.7+.55*fnoise(2.0,54)[...,None])
base=base*(1-orange[...,None])+np.array([.62,.34,.16])*orange[...,None]*.9
dark=np.clip((fnoise(1.8,55)-.6)*3,0,1)[...,None]; base=base*(1-.5*dark)
base*= (.72+.38*rid)[...,None]*(.9+.15*scales)[...,None]
pale=(rng.random((N,N))>.9996).astype(float); pale=np.clip(blur(pale,1.0)*16,0,1)[...,None]; base=base*(1-pale)+np.array([.8,.78,.6])*pale*.8
gy,gx=np.gradient(blur(rid*.6+scales*.5,1.2)); base*=np.clip(.95-(gx+gy)*N*.05,.55,1.2)[...,None]
fish=Image.fromarray((np.clip(base*1.3,0,1)*255).astype('uint8'))
def b64(im): b=io.BytesIO(); im.save(b,'JPEG',quality=88); return base64.b64encode(b.getvalue()).decode()
open('tex_rock2.b64','w').write(b64(rock)); open('tex_fish.b64','w').write(b64(fish)); open('tex_knob.b64','w').write(b64(knob))
rock.save('tex_rock2.png'); fish.save('tex_fish.png'); knob.save('tex_knob.png')
