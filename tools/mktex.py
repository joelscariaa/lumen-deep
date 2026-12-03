import numpy as np, base64, io
from PIL import Image, ImageFilter
rng=np.random.default_rng(11); N=512
def fnoise(beta, seed):
    r=np.random.default_rng(seed); f=np.fft.fftfreq(N)[:,None]**2+np.fft.fftfreq(N)[None,:]**2; f[0,0]=1
    sp=(r.normal(size=(N,N))+1j*r.normal(size=(N,N)))/f**(beta/2); sp[0,0]=0
    a=np.real(np.fft.ifft2(sp)); a-=a.min(); return a/a.max()
yy,xx=np.mgrid[0:N,0:N]/N
def blur(a,r):
    f=np.fft.fftfreq(N); g=np.exp(-2*(np.pi*r)**2*(f[:,None]**2+f[None,:]**2)); return np.real(np.fft.ifft2(np.fft.fft2(a)*g))
def emboss(h,k=6.0,lx=-1,ly=-1):
    h=blur(h,1.6); gy,gx=np.gradient(h); return np.clip(.9-(gx*lx+gy*ly)*k*N*.05,.55,1.25)
def pal(t,cols):
    t=np.clip(t,0,1)*(len(cols)-1); i=np.minimum(t.astype(int),len(cols)-2); f=(t-i)[...,None]; c=np.array(cols); return c[i]*(1-f)+c[i+1]*f
# ---- ROCK
h=fnoise(2.6,1); h2=fnoise(1.6,2); h3=fnoise(1.0,3)
warp=fnoise(2.8,4)
st=np.sin(2*np.pi*(6*yy+1.6*warp+.25*h2))*.5+.5            # sedimentary strata (integer cycles -> tiles)
rid=1-np.abs(fnoise(2.2,5)*2-1); cracks=np.clip((rid-.93)*16,0,1)
pits=np.clip((h3-.8)*5,0,1)*.6
mass=.6*h+.32*h2+.08*h3
t=np.clip(.55*mass+.45*st*(.6+.5*h2),0,1)
col=pal(t,[[.15,.17,.15],[.30,.27,.22],[.42,.34,.25],[.32,.37,.35],[.5,.48,.4]])
patch=fnoise(2.4,6); col=col*(1-.35*np.clip((patch-.55)*3,0,1))[...,None]+np.array([.05,.16,.07])*np.clip((patch-.55)*3,0,1)[...,None]*.9   # algae
lit=emboss(mass*1.0+.05*st,4)
col=col*lit[...,None]*(1-.75*cracks)[...,None]*(1-.4*pits)[...,None]
sp=(rng.random((N,N))>.9985).astype(float); sp=np.asarray(Image.fromarray((sp*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1))).astype(float)/255*4
col=col+np.clip(sp,0,1)[...,None]*np.array([.4,.4,.35])*.6   # barnacles
col=col*(.9+.2*blur(rng.random((N,N)),.8)[...,None]/blur(rng.random((N,N)),.8).mean())*1.0
rock=Image.fromarray((np.clip(col,0,1)*255).astype('uint8'))
# ---- SAND
n1=fnoise(2.4,7); n2=fnoise(1.2,8); w2=fnoise(3,9)
rip=.5+.5*np.sin(2*np.pi*(9*yy+3*w2+.5*xx*0+1.3*n1))*.9
sandh=.5*rip*.6+.3*n1+.2*n2
# pebbles: voronoi-ish blobs
P=np.zeros((N,N)); 
for _ in range(260):
    cx,cy=rng.random(2)*N; r=rng.uniform(3,9); dx=np.minimum(abs(xx*N-cx),N-abs(xx*N-cx)); dy=np.minimum(abs(yy*N-cy),N-abs(yy*N-cy))
    d=np.sqrt(dx**2+dy**2*1.3)/r; P=np.maximum(P,np.clip(1.2-d**2,0,1)*rng.uniform(.6,1))
sandh=sandh*(1-P)+P*1.1
c=pal(.25+.55*n2*.6+.35*rip*.4,[[.25,.24,.17],[.36,.34,.24],[.46,.43,.32]])
c=c*(1-P[...,None])+pal(rng.random((N,N))*.9,[[.3,.3,.28],[.45,.43,.38],[.52,.5,.45]])*P[...,None]
al=np.clip((fnoise(2.4,12)-.58)*3,0,1)[...,None]; c=c*(1-.5*al)+np.array([.07,.2,.09])*al*.5
c=c*emboss(sandh,3)[...,None]*1.15
sand=Image.fromarray((np.clip(c,0,1)*255).astype('uint8'))
def b64(im): b=io.BytesIO(); im.save(b,'JPEG',quality=88); return base64.b64encode(b.getvalue()).decode()
open('tex_rock.b64','w').write(b64(rock)); open('tex_sand.b64','w').write(b64(sand))
rock.save('tex_rock.png'); sand.save('tex_sand.png')
