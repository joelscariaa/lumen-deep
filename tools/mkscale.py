import numpy as np, base64, io
from PIL import Image
N=512; rng=np.random.default_rng(5)
def fnoise(beta, seed):
    r=np.random.default_rng(seed); f=np.fft.fftfreq(N)[:,None]**2+np.fft.fftfreq(N)[None,:]**2; f[0,0]=1
    sp=(r.normal(size=(N,N))+1j*r.normal(size=(N,N)))/f**(beta/2); sp[0,0]=0
    a=np.real(np.fft.ifft2(sp)); a-=a.min(); return a/a.max()
def blur(a,r):
    f=np.fft.fftfreq(N); g=np.exp(-2*(np.pi*r)**2*(f[:,None]**2+f[None,:]**2)); return np.real(np.fft.ifft2(np.fft.fft2(a)*g))
yy,xx=np.mgrid[0:N,0:N].astype(float)
cw,ch=16,16
wx=fnoise(3.0,21)*5-2.5; wy=fnoise(3.0,22)*5-2.5
X=xx+wx; Y=yy+wy
row=(Y//ch).astype(int); off=(row%2)*cw/2
u=((X+off)%cw)/cw-.5; v=(Y%ch)/ch-.5
cid=((X+off)//cw).astype(int)*7+row*131
rr=np.random.default_rng(1).random(4096); var=rr[cid%4096]
d=np.abs(u)*.95+np.abs(v)*.7               # rounded diamond metric
body=np.clip(1-d*1.35,0,1)                   # raised scale centre
body=np.sqrt(body)
rim=np.clip(1-np.abs(d-.52)*9,0,1)           # lit leading edge
shade=np.clip(.5+(-v)*.9,0,1)                # each scale lighter on its free edge
tone=fnoise(2.6,11)                           # large patches: dark steel <-> silver
lum=.22+.5*tone+.25*var[...,None][...,0]*.5
base=np.stack([.20+.35*tone,.27+.37*tone,.36+.36*tone],-1)           # blue-steel -> silver
col=base*(.55+.6*body[...,None])*(.7+.5*shade[...,None])
col+=rim[...,None]*np.array([.4,.45,.5])*.45
col*= (.85+.3*var)[...,None]
col=col*(.7+.3*np.clip(body*3,0,1))[...,None]
col+=np.random.default_rng(3).normal(0,.008,(N,N,1))
Image.fromarray((np.clip(col*1.25,0,1)*255).astype('uint8')).save('tex_scale.png')
b=io.BytesIO(); Image.fromarray((np.clip(col*1.25,0,1)*255).astype('uint8')).save(b,'JPEG',quality=90)
open('tex_scale.b64','w').write(base64.b64encode(b.getvalue()).decode())
