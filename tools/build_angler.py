"""Sculpts the anglerfish as a distance field, meshes it and packs it for index.html.
Run: blender -b --factory-startup --python tools/build_angler.py -- out.bin [preview.png]
Space matches the game: forward = -z, up = +y. Original model, no third-party assets."""
import bpy, sys, struct
import numpy as np, openvdb
args = sys.argv[sys.argv.index('--')+1:]
rng = np.random.default_rng(7)
H = .026; LO = np.array([-1.5,-1.55,-2.0]); N = np.array([116,116,200])
ax = [LO[i] + H*np.arange(N[i]) for i in range(3)]
X, Y, Z = np.meshgrid(*ax, indexing='ij'); X, Y, Z = (a.astype(np.float32) for a in (X, Y, Z)); AX = np.abs(X)

def ell(c, r, rx=0, x=X):
    y, z = Y-c[1], Z-c[2]
    if rx: s, k = np.sin(rx), np.cos(rx); y, z = k*y+s*z, -s*y+k*z
    q = np.sqrt(((x-c[0])/r[0])**2 + (y/r[1])**2 + (z/r[2])**2); return (q-1)*min(r)*(.55+.45*np.clip(q,0,1))
def smin(a, b, k): h = np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def smax(a, b, k): return -smin(-a,-b,k)
def noise(f, seed):                                         # cheap smooth 3D noise from rotated sines
    r = np.random.default_rng(seed); v = 0
    for _ in range(7):
        d = r.normal(size=3); d /= np.linalg.norm(d); v = v + np.sin((X*d[0]+Y*d[1]+Z*d[2])*f*(.8+.5*r.random())+r.random()*6.28)
    return v/7

# ---- trunk
body = ell((0,.06,-.22),(.93,.9,1.12))
body = smin(body, ell((0,.1,.75),(.62,.72,1.0)), .42)
body = smin(body, ell((0,.12,1.6),(.25,.46,1.0)), .4)
body = smin(body, ell((0,.12,2.45),(.085,.36,.5)), .28)
body = smin(body, ell((0,.62,-.3),(.42,.34,.8)), .3)                      # hump
body = smin(body, ell((.6,.5,-.82),(.27,.2,.36), .2, AX), .2)             # brow ridges
body = smin(body, ell((.70,-.02,-.62),(.24,.42,.5), 0, AX), .25)          # cheek muscle
# ---- mouth: a wide up-turned gape, and the space the jaw swings in
body0 = body
gape = ell((0,-.1,-1.22),(.80,.44,.98), .32)
body = smax(body, -gape, .09)
body = smax(body, -ell((0,-.78,-.95),(1.05,.62,.98), .1), .1)
lip = np.abs(ell((0,-.06,-1.12),(.80,.47,.9), .32))
# ---- lower jaw (own mesh): thick bowl with a heavy underbite
bowl = ell((0,-.40,-.82),(.90,.60,1.0), .16)
jaw = smax(bowl, -ell((0,-.22,-.88),(.73,.50,.86), .16), .07)
cut = Y + .30 - .10*(Z+.8) - .10*np.cos(X*2.2)
jaw = smax(jaw, cut, .08); jaw = smax(jaw, Z-.02, .12)
jaw = smin(jaw, ell((0,-.74,-1.45),(.34,.16,.26)), .16)                    # chin
# ---- eyes, gills, folds, warts
eye = np.sqrt((AX-.745)**2 + (Y-.47)**2 + (Z+.80)**2)
body = smax(body, -(eye-.125), .03); lid = np.maximum(np.maximum(eye-.185,-(eye-.128)), -(AX*.75-(Z+.80)*.45+(Y-.47)*.15-.645)); body = smin(body, lid, .035)
gz = .30 + .22*np.cos((Y+.15)*2.4); groove = np.exp(-((Z-gz)/.05)**2)*np.exp(-((Y+.12)/.48)**4)
body = body + .075*groove - .05*np.exp(-((Z-gz+.13)/.09)**2)*np.exp(-((Y+.12)/.5)**4)
fold = np.sin(Z*13+2.2*np.cos(Y*3)+noise(3,1)*2)
bump = .007*fold*np.clip((Z-.1)*1.2,0,1) + .042*noise(4.2,2) + .022*noise(10,3)
wart = np.zeros_like(X)
P = rng.normal(size=(420,3)); P /= np.linalg.norm(P,axis=1)[:,None]
for p in P:                                                 # dermal spinules, denser on the back
    if p[1] < -.35 and rng.random() < .6: continue
    t = rng.random(); c = np.array([p[0]*.95, .06+p[1]*.93, -.35+p[2]*1.1]) if t < .55 else np.array([p[0]*.60, .1+p[1]*.7, .3+rng.random()*1.7])
    if c[2] < -.95 and c[1] < .45: continue
    s = .026+.05*rng.random()**3; i0 = np.maximum(((c-s*2.6-LO)/H).astype(int),0); i1 = np.minimum(((c+s*2.6-LO)/H).astype(int)+1,N)
    sl = tuple(slice(a,b) for a,b in zip(i0,i1)); d2 = (X[sl]-c[0])**2+(Y[sl]-c[1])**2+(Z[sl]-c[2])**2
    wart[sl] = np.maximum(wart[sl], s*.75*np.exp(-d2/(s*s*.8)))
ridge = .05*np.maximum(0,np.sin(Z*9))*np.exp(-(X/.07)**2)*(Y>.3)*np.clip((Z+.5)*2,0,1)
inside = np.clip(-gape*14,0,1)
body = body - (bump+wart+ridge)*(1-inside); jaw = jaw - .045*noise(4.2,2)*.7 - .02*noise(11,5) - .03*np.exp(-(lip/.06)**2)
# ---- fishing rod
def rod(v): u=1-v; a,b,c,d=[np.array(q,float) for q in ((0,.80,-.66),(0,2.4,-.6),(0,2.6,-1.9),(0,1.85,-2.35))]; return u**3*a+3*u*u*v*b+3*u*v*v*c+v**3*d

def mesh(sdf, tris, mat, part):
    g = openvdb.FloatGrid(1.0); g.copyFromArray(np.clip(sdf,-.12,.12).astype(np.float32)); p, t, q = g.convertToPolygons(0.0, 0.0) if hasattr(g,'convertToPolygons') else g.convertToQuads(0.0)+(None,)
    if q is None: p, q = p, t; t = np.zeros((0,3),int)
    p = p*H+LO; me = bpy.data.meshes.new('m'); me.from_pydata(p.tolist(), [], [list(map(int,f)) for f in t]+[list(map(int,f)) for f in q]); ob = bpy.data.objects.new('m',me); bpy.context.collection.objects.link(ob)
    # keep the largest shell only
    bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    m = ob.modifiers.new('t','TRIANGULATE'); d = ob.modifiers.new('d','DECIMATE'); d.ratio = min(1, tris/(2*len(q)+len(t)))
    ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v = np.array([x.co for x in ev.vertices]); f = np.array([x.vertices[:] for x in ev.polygons]); ob.select_set(False); bpy.data.objects.remove(ob)
    par = np.arange(len(v))
    def root(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for a,b,c in f:
        ra=root(a); par[root(b)]=ra; par[root(c)]=ra
    r = np.array([root(i) for i in range(len(v))]); big = np.bincount(r).argmax(); keep = r==big; m2 = np.cumsum(keep)-1; f = m2[f[keep[f[:,0]]]]; v = v[keep]
    a,b,c = v[f[:,0]],v[f[:,1]],v[f[:,2]]
    if np.einsum('ij,ij->i',a,np.cross(b,c)).sum() < 0: f = f[:,::-1]
    return v, f, mat, part

allsdf = np.minimum(body, jaw)
def samp(S, p):
    q = np.clip((p-LO)/H,0,N-1.001); i = q.astype(int); w = q-i; o = 0
    for k in range(8):
        d = np.array([k&1,k>>1&1,k>>2&1]); j = i+d; o = o + S[j[:,0],j[:,1],j[:,2]]*np.prod(np.where(d,w,1-w),axis=1)
    return o
def grad(S,p): e=H*1.1; g=np.stack([samp(S,p+d)-samp(S,p-d) for d in np.eye(3)*e],1); return g/np.maximum(np.linalg.norm(g,axis=1),1e-6)[:,None]
def occl(p,n):
    o = 0
    for k,d in enumerate((.06,.13,.24,.4)): o = o + np.clip(d-samp(allsdf,p+n*d),0,d)/d*(.42,.3,.2,.14)[k]
    return np.clip(1-o*.95,.06,1)
def sweep(curve, rad, nu, nv):
    v=[];f=[]
    for j in range(nv+1):
        t=j/nv; c=curve(t); d=curve(min(1,t+.01))-curve(max(0,t-.01)); d/=np.linalg.norm(d); a=np.array([1.,0,0]) if abs(d[0])<.9 else np.array([0,1.,0]); b=np.cross(d,a); b/=np.linalg.norm(b); e=np.cross(d,b)
        for i in range(nu): th=i/nu*6.2832; v.append(c+rad(t)*(np.cos(th)*b+np.sin(th)*e))
    for j in range(nv):
        for i in range(nu): a0=j*nu+i; b0=j*nu+(i+1)%nu; f+= [[a0,b0,a0+nu],[b0,b0+nu,a0+nu]]
    v=np.array(v); f=np.array(f); a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]; nn=np.zeros_like(v); fn=np.cross(b-a,c-a)
    for k in range(3): np.add.at(nn,f[:,k],fn)
    nn/=np.maximum(np.linalg.norm(nn,axis=1),1e-9)[:,None]; mid=v.reshape(nv+1,nu,3).mean(1).repeat(nu,0)
    if (nn*(v-mid)).sum()<0: f=f[:,::-1]; nn=-nn
    return v,f,nn

out=[]   # (verts, faces, normals, ao, mat, part)   mat: 0 skin 1 mouth 2 tooth 3 eye 4 rod   part: 0 body 1 jaw
for S,tr,part in ((body,15000,0),(jaw,5200,1)):
    v,f,_,_ = mesh(S,tr,0,part); n=grad(S,v); ao=occl(v,n); g=samp(gape,v)
    m = np.where((g<.035)&(v[:,2]<-.25),1,0) if part==0 else np.where((samp(ell((0,-.22,-.88),(.73,.50,.86),.16),v)<.03),1,0)
    out.append((v,f,n,ao,m,part))
def teeth(up):
    n = 17 if up else 19
    for k in range(n):
        a = (-1.18+2.36*k/(n-1)) + rng.normal()*.03; L = (.20+.34*rng.random()**1.3)*(1.15-.35*abs(a)) + (.16 if k%4==1 else 0)
        ys = np.arange(-.9,.75,.01)
        if up:                                               # just inside the rim, where the gape meets the outer skin
            x = np.sin(a)*.70; zz = np.arange(-1.5,-.25,.012); hit = None
            for z in zz:
                pts = np.stack([np.full_like(ys,x),ys,np.full_like(ys,z)],1); g = samp(gape,pts); w = np.where(g<0)[0]
                if len(w) and w[-1]+1 < len(ys) and samp(body0,pts[w[-1]:w[-1]+1])[0] < -.10: hit = (z,w[-1]); break
            if hit is None: continue
            r0 = np.array([x,0,hit[0]]); ins = [hit[1]]
        else:
            r0 = np.array([np.sin(a)*.81,0,-.78-np.cos(a)*.82])
            for _ in range(14):
                pts = np.stack([np.full_like(ys,r0[0]),ys,np.full_like(ys,r0[2])],1); ins = np.where(samp(jaw,pts)<-.02)[0]
                if len(ins): break
                r0[0] *= .965; r0[2] = r0[2]*.965-.78*.035
            if not len(ins): continue
        y0 = ys[ins[0]]+.06 if up else ys[ins[-1]]-.05
        base=np.array([r0[0],y0,r0[2]]); d=np.array([-np.sin(a)*.10,-1 if up else 1,.16+.1*rng.random()]); bend=np.array([-np.sin(a)*.12,0,.20])
        v,f,nn=sweep(lambda t:base+d*L*t+bend*L*t*t, lambda t:.034*(1-t)**.75*(.8+.5*L)+.0025, 6, 5); out.append((v,f,nn,np.clip(.45+np.linspace(0,1,6).repeat(6)*.7,0,1),np.full(len(v),2),0 if up else 1))
teeth(True); teeth(False)
for s in (-1,1):
    th,ph=np.meshgrid(np.linspace(0,2*np.pi,21)[:-1],np.linspace(.02,np.pi-.02,13)); nn=np.stack([np.sin(ph)*np.cos(th),np.cos(ph),np.sin(ph)*np.sin(th)],-1).reshape(-1,3); v=nn*.127+[s*.745,.47,-.80]
    f=np.array([q for j in range(12) for i in range(20) for q in ([j*20+i,j*20+(i+1)%20,j*20+20+i],[j*20+(i+1)%20,j*20+20+(i+1)%20,j*20+20+i])]); out.append((v,f,nn,np.ones(len(v)),np.full(len(v),3),0))
v,f,nn=sweep(rod,lambda t:.062*(1-t)**.8+.02+.006*np.sin(t*70),8,40); out.append((v,f,nn,np.full(len(v),.9),np.full(len(v),4),0))
tot=[np.concatenate([o[k] for o in out]) for k in (0,2,3,4)]; F=[];b=0
for o in out: F.append(o[1]+b); b+=len(o[0])
F=np.concatenate(F).astype(int); V,Nn,AO,MT=tot; PT=np.concatenate([np.full(len(o[0]),o[5]) for o in out])
# reorder vertices by first use so indices delta-pack well
seen={}; order=[]
for i in F.ravel():
    if i not in seen: seen[i]=len(order); order.append(i)
order=np.array(order); F=np.array([seen[i] for i in F.ravel()]); V,Nn,AO,MT,PT=(a[order] for a in (V,Nn,AO,MT,PT))
Q=np.round(V/4*32767).astype('<i2'); nb=np.round(Nn*127).astype('i1'); a8=np.round(AO*255).astype('u1'); mp=(MT+PT*8).astype('u1')
with open(args[0],'wb') as fo: fo.write(struct.pack('<II',len(V),len(F))); [fo.write(Q[:,k].tobytes()) for k in range(3)]; [fo.write(nb[:,k].tobytes()) for k in range(3)]; fo.write(a8.tobytes()); fo.write(mp.tobytes()); fo.write(F.astype('<u2').tobytes())
print('PACK verts',len(V),'tris',len(F)//3)
if len(args)>1:
    me=bpy.data.meshes.new('p'); me.from_pydata([(x,-z,y) for x,y,z in V],[],F.reshape(-1,3).tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); ob=bpy.data.objects.new('p',me); 
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o is not ob]
    bpy.context.collection.objects.link(ob)
    ca=me.color_attributes.new('c','FLOAT_COLOR','POINT'); pal=np.array([[.16,.09,.055],[.22,.03,.03],[.75,.68,.5],[.02,.03,.03],[.2,.13,.08]]); col=pal[MT]*AO[:,None]; ca.data.foreach_set('color',np.c_[col,np.ones(len(V))].ravel().astype('f'))
    mt=bpy.data.materials.new('m'); mt.use_nodes=True; nt=mt.node_tree; bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='c'; nt.links.new(at.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.38; me.materials.append(mt)
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.render.resolution_x=640; sc.render.resolution_y=520; sc.world=bpy.data.worlds.new('w'); sc.world.use_nodes=True; next(n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=(.05,.09,.08,1)
    from mathutils import Vector
    for loc,e,c in (((3,4,5),450,(.8,1,.95)),((-4,-1,2),160,(1,.7,.4))): L=bpy.data.lights.new('l','AREA'); L.energy=e; L.size=2; L.color=c; o=bpy.data.objects.new('l',L); o.location=loc; o.rotation_euler=(Vector((0,0,0))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
    cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam
    for i,(loc,t) in enumerate((((3.2,5.2,1.2),(0,0,.1)),((5.6,-.6,1.0),(0,-.6,.2)),((2.4,-6.2,3.0),(0,-.3,.2)))): cam.location=loc; cam.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=args[1].replace('.png',f'{i}.png'); bpy.ops.render.render(write_still=True)
