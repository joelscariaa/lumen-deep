"""Models the snow road car (a small 4x4 with a plough) and one wheel, and packs them for index.html.
Run: blender -b --factory-startup --python tools/build_car.py -- outdir [preview.png]
Writes car.bin and wheel.bin. Then: python tools/pack_model.py car.bin index.html CAR
Space matches the game: forward = -z, up = +y, ground at y = 0. Original model, no third-party assets."""
import bpy, bmesh, sys, struct, math
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
args = sys.argv[sys.argv.index('--')+1:]
rng = np.random.default_rng(4)
PAINT, GLASS, BLACK, STEEL, HEAD, TAIL, SNOW, CANVAS, PLATE, PLOUGH, AMBER = range(11)      # AMBER .. AMBER+3 = the four charge lamps
parts = []                                                                                # (bmesh, material)

def cab(p):                                                                               # the cabin leans in towards the roof
    k = max(0., (p.y - .98)/.60)
    if k > 0: p.x *= 1 - .11*min(k, 1.15); p.z += (.30*k*min(1, -p.z/.5) if p.z < 0 else -.10*k*min(1, p.z/1.5))
    return p
def put(bm, mat, fn=None, M=None):
    if M: bm.transform(M)
    if fn:
        for v in bm.verts: v.co = fn(v.co.copy())
    parts.append((bm, mat)); return bm
def box(c, s, mat, b=.02, seg=2, fn=None, M=None, cut=.30):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bm.transform(Matrix.Diagonal((*s, 1)))
    if b: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(b, min(s)*.49), segments=seg, profile=.5, affect='EDGES')
    for ax in range(3):                                                                   # enough points for soft shading and bending
        n = int(s[ax]/cut)
        for k in range(1, n+1):
            co = [0,0,0]; co[ax] = -s[ax]/2 + s[ax]*k/(n+1); no = [0,0,0]; no[ax] = 1
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=co, plane_no=no)
    bm.transform(Matrix.Translation(c)); return put(bm, mat, fn, M)
def lathe(prof, mat, n=24, axis='z', c=(0,0,0), fn=None, caps=True):                                 # prof: (radius, height) pairs
    bm = bmesh.new(); rings = [[bm.verts.new((r*math.cos(a), r*math.sin(a), h)) for a in (2*math.pi*k/n for k in range(n))] for r, h in prof]
    for a, b in zip(rings, rings[1:]):
        for k in range(n): bm.faces.new((a[k], a[(k+1)%n], b[(k+1)%n], b[k]))
    for q in (rings[0], rings[-1]) if caps else (): bm.faces.new(q)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if axis == 'x': bm.transform(Matrix.Rotation(math.pi/2, 4, 'Y'))
    if axis == 'y': bm.transform(Matrix.Rotation(-math.pi/2, 4, 'X'))
    bm.transform(Matrix.Translation(c)); return put(bm, mat, fn)
def rod(pts, r, mat, n=8, fn=None):
    bm = bmesh.new(); pts = [Vector(p) for p in pts]; rings = []
    for k, p in enumerate(pts):
        d = (pts[min(k+1, len(pts)-1)] - pts[max(k-1, 0)]).normalized(); u = d.cross(Vector((0,1,0)) if abs(d.y) < .9 else Vector((1,0,0))).normalized(); w = d.cross(u)
        rings.append([bm.verts.new(p + u*r*math.cos(a) + w*r*math.sin(a)) for a in (2*math.pi*j/n for j in range(n))])
    for a, b in zip(rings, rings[1:]):
        for j in range(n): bm.faces.new((a[j], a[(j+1)%n], b[(j+1)%n], b[j]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return put(bm, mat, fn)
def cut(bm, cyls):                                                                        # wheel arches
    me = bpy.data.meshes.new('a'); bm.to_mesh(me); o = bpy.data.objects.new('a', me); bpy.context.collection.objects.link(o)
    for c, r, w in cyls:
        b2 = bmesh.new(); bmesh.ops.create_cone(b2, cap_ends=True, segments=36, radius1=r, radius2=r, depth=w, matrix=Matrix.Translation(c) @ Matrix.Rotation(math.pi/2, 4, 'Y'))
        m2 = bpy.data.meshes.new('b'); b2.to_mesh(m2); o2 = bpy.data.objects.new('b', m2); bpy.context.collection.objects.link(o2)
        m = o.modifiers.new('c', 'BOOLEAN'); m.object = o2; m.operation = 'DIFFERENCE'; m.solver = 'EXACT'
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); bm.clear(); bm.from_mesh(e.to_mesh())
    for q in list(bpy.data.objects): bpy.data.objects.remove(q)
S = (-1, 1); WZ, WY, WR = 1.04, .36, .36

# ---- body
b = box((0,.70,.02), (1.42,.62,3.16), PAINT, .075, 3, cut=.26); cut(b, [((s*.62,WY,z), .435, .62) for s in S for z in (-WZ, WZ)])
b = box((0,1.03,-1.05), (1.24,.17,1.04), PAINT, .06, 3); [setattr(v.co, 'y', v.co.y - .07*max(0, (-v.co.z - .6))) for v in b.verts]
box((0,1.095,-1.02), (.46,.06,.74), PAINT, .028, 2, fn=lambda p: Vector((p.x, p.y - .07*max(0, -p.z - .6), p.z)))
box((0,1.28,.52), (1.40,.62,2.10), PAINT, .085, 3, fn=cab, cut=.22)                      # cabin
for s in S:
    for z in (-WZ, WZ):                                                                   # flared arches
        bm = bmesh.new(); prof = [(.425,-.05),(.47,-.05),(.49,.02),(.47,.09),(.425,.09)]; R = []
        for k in range(15):
            a = math.pi*(k/14)*1.16 - .25; R.append([bm.verts.new((s*(.69+h), WY + r*math.sin(a), z + r*math.cos(a))) for r, h in prof])
        for p, q in zip(R, R[1:]):
            for j in range(5): bm.faces.new((p[j], p[(j+1)%5], q[(j+1)%5], q[j]))
        bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); put(bm, BLACK)
    box((s*.72,.36,0), (.16,.05,1.12), STEEL, .018)                                       # side step
    box((s*.713,.86,.02), (.012,.035,2.9), BLACK, .004, 1)                                # rubbing strip
    # side windows, door gaps, handles
    for z0, z1 in ((-.40,.36),(.44,1.44)):
        box((s*.700,1.285,(z0+z1)/2), (.020,.40,z1-z0), BLACK, .009, 1, fn=cab); box((s*.707,1.285,(z0+z1)/2), (.020,.34,z1-z0-.07), GLASS, .009, 1, fn=cab, cut=.4)
    for z in (-.50,.40): box((s*.711,.80,z), (.004,.46,.014), BLACK, 0)
    box((s*.711,.575,-.05), (.004,.014,.90), BLACK, 0); box((s*.722,.93,.28), (.022,.03,.13), BLACK, .008, 1)
    rod([(s*.66,1.08,-.48),(s*.80,1.12,-.52),(s*.83,1.16,-.52)], .014, BLACK, 6); box((s*.86,1.23,-.52), (.15,.20,.055), BLACK, .025, 2); box((s*.86,1.23,-.488), (.12,.165,.006), STEEL, 0)
    box((s*.62,.27,1.47), (.22,.24,.018), BLACK, .006, 1)                                 # mud flaps
    # lamps
    lathe([(.150,0),(.155,-.03),(.135,-.055),(.128,-.045)], STEEL, 24, c=(s*.46,.80,-1.56)); lathe([(.128,0),(.122,-.035),(.08,-.058),(.03,-.066)], HEAD, 24, c=(s*.46,.80,-1.56))
    lathe([(.045,0),(.04,-.03),(.01,-.038)], TAIL, 12, c=(s*.62,.99,-1.555))
    box((s*.60,.80,1.612), (.17,.36,.03), BLACK, .012, 1)
    for y, m in ((.885,TAIL),(.735,TAIL)): lathe([(.066,0),(.062,.022),(.035,.036),(.006,.04)], m, 18, c=(s*.60,y,1.622))
# windscreen and back window follow the lean of the cabin
w0 = lambda p: cab(Vector((p.x, p.y, -.535 + (p.z)))); w1 = lambda p: cab(Vector((p.x, p.y, 1.575 + p.z)))
box((0,1.285,0), (1.20,.42,.02), BLACK, .009, 1, fn=w0); box((0,1.285,-.008), (1.12,.35,.02), GLASS, .009, 1, fn=w0, cut=.4)
box((0,1.32,0), (1.08,.36,.02), BLACK, .009, 1, fn=w1); box((0,1.32,.008), (1.00,.29,.02), GLASS, .009, 1, fn=w1, cut=.4)
for x in (-.30,.18): rod([(x,1.10,-.56),(x+.12,1.24,-.505),(x+.17,1.36,-.45)], .008, BLACK, 5)
# nose
box((0,.80,-1.565), (.62,.27,.03), BLACK, .012, 1)
for k in range(6): box((0,.70+k*.04,-1.588), (.58,.014,.02), STEEL, .004, 1)
box((0,.47,-1.62), (1.46,.15,.16), BLACK, .04, 2); box((0,.47,1.68), (1.46,.14,.14), BLACK, .035, 2)
# rear door: gap lines, spare wheel in a painted cover, plate, tow hook, exhaust, ladder
for x in (-.47,.47): box((x,.82,1.602), (.012,.62,.006), BLACK, 0)
lathe([(.30,0),(.335,.03),(.335,.14),(.30,.185)], BLACK, 30, c=(0,.90,1.60)); lathe([(.292,.17),(.285,.195),(.22,.212),(.10,.218),(.02,.22)], PAINT, 30, c=(0,.90,1.60)); lathe([(.303,.150),(.312,.178),(.292,.196),(.286,.186)], STEEL, 30, c=(0,.90,1.60)); lathe([(.05,.21),(.045,.235),(.01,.24)], STEEL, 12, c=(0,.90,1.60))
box((0,.475,1.755), (.36,.095,.012), PLATE, .004, 1); rod([(.44,.30,1.5),(.44,.29,1.74)], .030, STEEL, 10); rod([(0,.36,1.7),(0,.34,1.80),(0,.40,1.83)], .018, STEEL, 7)
for x in (.44,.60): rod([(x,.62,1.67),(x,1.05,1.67),(x*.93,1.60,1.55),(x*.92,1.72,1.48)], .013, STEEL, 6)
for k in range(5): y = .72+k*.2; rod([(.44*(1 if y<1 else .96),y,1.67-max(0,y-1.05)*.20),(.60*(1 if y<1 else .96),y,1.67-max(0,y-1.05)*.20)], .010, STEEL, 5)
rod([(.72,.95,-.75),(.74,1.12,-.62),(.68,1.40,-.42),(.655,1.66,-.27),(.655,1.72,-.30)], .032, BLACK, 9)    # snorkel
# roof rack and what is strapped to it
RY = 1.70
for s in S:
    rod([(s*.60,RY,-.12),(s*.60,RY,1.40)], .017, BLACK, 7); rod([(s*.60,RY+.10,-.10),(s*.60,RY+.10,1.40)], .014, BLACK, 7)
    for z in (-.10,.40,.90,1.40): rod([(s*.60,RY+.10,z),(s*.60,RY-.11,z)], .012, BLACK, 5)
for z in (-.10,.15,.40,.65,.90,1.15,1.40): rod([(-.60,RY,z),(.60,RY,z)], .011, BLACK, 5)
for z in (-.10,1.40): rod([(-.60,RY+.10,z),(.60,RY+.10,z)], .014, BLACK, 6)
box((-.27,RY+.13,.42), (.52,.24,.58), CANVAS, .035, 2); box((-.27,RY+.13,.42), (.545,.255,.035), BLACK, .01, 1)
rod([(.30,RY+.13,.10),(.30,RY+.14,.45),(.31,RY+.13,.86)], .13, CANVAS, 14); [rod([(.30,RY+.13,z-.02),(.30,RY+.13,z+.02)], .137, BLACK, 14) for z in (.26,.66)]
for x in (-.40,-.21): box((x,RY+.15,1.06), (.15,.27,.34), PAINT, .035, 2)
box((.22,RY+.10,1.12), (.50,.18,.30), CANVAS, .02, 1)
for k in range(4):                                                                        # charge lamps face back, driving lamps face forward
    x = -.42 + k*.28; lathe([(.02,-.06),(.085,-.045),(.092,0),(.088,.012)], BLACK, 18, c=(x,RY+.12,1.47)); lathe([(.080,.004),(.076,.016),(.045,.030),(.006,.034)], AMBER+k, 18, c=(x,RY+.12,1.47))
    lathe([(.02,.06),(.088,.045),(.096,0),(.092,-.012)], BLACK, 18, c=(x,RY+.10,-.17)); lathe([(.084,-.004),(.08,-.016),(.05,-.030),(.006,-.034)], HEAD, 18, c=(x,RY+.10,-.17))
# snow lying on it: soft, uneven slabs
def drift(c, s, sd):
    n, m = 18, 14; bm = bmesh.new(); G = []; f = lambda x, z: .5 + .25*math.sin(x*7+sd) + .25*math.sin(z*6+sd*2+x*3)
    for j in range(m+1):
        r = []
        for i in range(n+1):
            u, v = i/n*2-1, j/m*2-1; e = max(0, 1 - max(abs(u), abs(v))**6*1.0) * max(0, 1-(abs(u)**3.2+abs(v)**3.2)*.42); w = 1 + .05*math.sin(9*u+sd+4*v)
            r.append(bm.verts.new((c[0]+u*s[0]/2*w, c[1]+s[1]*e**.5*(.55+.7*f(u, v)) - .015, c[2]+v*s[2]/2*w)))
        G.append(r)
    for j in range(m):
        for i in range(n): bm.faces.new((G[j][i], G[j+1][i], G[j+1][i+1], G[j][i+1]))
    return bm
put(drift((0,1.585,.66), (1.16,.085,1.62), 1), SNOW); put(drift((-.30,1.09,-.92), (.62,.05,.72), 3), SNOW, lambda p: Vector((p.x, p.y - .07*max(0, -p.z - .6), p.z))); put(drift((-.27,RY+.245,.42), (.50,.07,.56), 5), SNOW)
put(drift((0,.545,1.68), (1.36,.045,.12), 2), SNOW); put(drift((.22,RY+.185,1.12), (.48,.06,.28), 8), SNOW)
# plough: a curved V of steel with a worn cutting edge, and its arms
for s in S:
    bm = bmesh.new(); G = []
    for i in range(13):
        u = i/12; x = s*.92*u; z0 = -2.10 + .30*u; r = []
        for j in range(10): a = j/9; r.append(bm.verts.new((x, .07 + .50*a*(1+.10*u), z0 + .20*math.sin(a*math.pi*.95) - .07*a)))
        G.append(r)
    for i in range(12):
        for j in range(9): bm.faces.new((G[i][j], G[i+1][j], G[i+1][j+1], G[i][j+1]))
    ge = bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.035); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); put(bm, PLOUGH)
    rod([(s*.40,.36,-1.78),(s*.44,.40,-1.50)], .04, BLACK, 8)
    for u in (.35,.72): box((s*.92*u,.33,-1.86+.30*u), (.03,.42,.05), PLOUGH, .008, 1)
    rod([(s*.90,.55,-1.83),(s*.90,1.12,-1.83)], .010, BLACK, 5); lathe([(.028,0),(.028,.06)], TAIL, 8, 'y', (s*.90,1.10,-1.83))
rod([(.60,1.55,-.18),(.62,2.35,.05)], .006, BLACK, 4)
CARP = parts; parts = []

# ---- wheel, axle along x, centred
lathe([(.215,-.125),(.30,-.135),(.335,-.115),(.340,-.04),(.340,.04),(.335,.115),(.30,.135),(.215,.125),(.205,.0),(.215,-.125)], BLACK, 40, 'x', caps=False)
for k in range(20):
    a = 2*math.pi*k/20
    for s in S: box((s*.066, .348, 0), (.115,.030,.062), BLACK, .008, 1, M=Matrix.Rotation(a + s*.08, 4, 'X') @ Matrix.Rotation(s*.35, 4, 'Y'))
for s in S:
    lathe([(.212,s*.105),(.222,s*.128),(.205,s*.130),(.190,s*.085),(.05,s*.055)], STEEL, 30, 'x'); lathe([(.055,s*.06),(.055,s*.118),(.03,s*.130),(.004,s*.131)], STEEL, 12, 'x')
    for k in range(8): box((s*.082,.125,0), (.05,.13,.050), STEEL, .014, 1, M=Matrix.Rotation(2*math.pi*k/8, 4, 'X'))
WHEEL = parts

def export(ps, path, others=(), ground=True):
    V, F, Mt = [], [], []; tree_v, tree_f = [], []
    for bm, mat in ps:
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.normal_update()
        for e in bm.edges: e.smooth = len(e.link_faces) == 2 and e.calc_face_angle(3) < math.radians(38)
        for f in bm.faces:
            if f.calc_area() < 1e-9: continue
            idx = []
            for l in f.loops:                                                             # smooth inside a crease group, hard across it
                fs, todo, n = {f}, [f], Vector()
                while todo:
                    g = todo.pop()
                    for e in g.edges:
                        if l.vert in e.verts and e.smooth:
                            for h in e.link_faces:
                                if h not in fs: fs.add(h); todo.append(h)
                for g in fs: n += g.normal*g.calc_area()
                n = n.normalized() if n.length > 0 else f.normal
                idx.append((tuple(round(q*8191.75) for q in l.vert.co), tuple(round(q*24) for q in n), mat, tuple(n)))
            F.append(idx)
        o = len(tree_v); bm.verts.index_update(); tree_v += [v.co.copy() for v in bm.verts]; tree_f += [[v.index + o for v in f.verts] for f in bm.faces]
    if ground: o = len(tree_v); tree_v += [Vector((-5,0,-5)),Vector((5,0,-5)),Vector((5,0,5)),Vector((-5,0,5))]; tree_f += [[o,o+1,o+2],[o,o+2,o+3]]
    bvh = BVHTree.FromPolygons(tree_v, tree_f); key, P, NN, AO, MM, I = {}, [], [], [], [], []
    dirs = rng.normal(size=(56,3)); dirs /= np.linalg.norm(dirs, axis=1)[:,None]
    for idx in F:
        t = []
        for p, nq, mat, n in idx:
            k = (p, nq, mat)
            if k not in key:
                key[k] = len(P); nv = Vector(n); q = Vector(p)/8191.75 + nv*.006; hit = tot = 0
                for d in dirs:
                    d = Vector(d); c = d.dot(nv)
                    if c < 0: d, c = -d, -c
                    tot += c; r = bvh.ray_cast(q, d, .9)
                    if r[0] is not None: hit += c*(1 - (r[3]/.9)**1.5*.8)
                P.append(p); NN.append(n); MM.append(mat); AO.append(max(.08, 1 - hit/tot))
            t.append(key[k])
        I += t
    # order points by first use so neighbours in the file are neighbours in space
    P = np.array(P, '<i2'); I = np.array(I, '<u2'); assert len(P) < 65536
    with open(path, 'wb') as f:
        f.write(struct.pack('<II', len(P), len(I))); [f.write(P[:,k].tobytes()) for k in range(3)]
        N8 = np.clip(np.round(np.array(NN)*127), -127, 127).astype('i1'); [f.write(N8[:,k].tobytes()) for k in range(3)]
        f.write(np.round(np.array(AO)*255).astype('u1').tobytes()); f.write(np.array(MM, 'u1').tobytes()); f.write(I.tobytes())
    print('PACK', path, len(P), 'points', len(I)//3, 'triangles')
export(CARP, args[0] + '/car.bin'); export(WHEEL, args[0] + '/wheel.bin', ground=False)

if len(args) > 1:                                                                         # quick look
    COL = {PAINT:(.55,.03,.02),GLASS:(.02,.03,.04),BLACK:(.02,.02,.022),STEEL:(.5,.5,.52),HEAD:(1,.9,.6),TAIL:(.8,.02,.01),SNOW:(.9,.93,1),CANVAS:(.25,.2,.1),PLATE:(.7,.6,.2),PLOUGH:(.35,.33,.3)}
    turn = Matrix.Rotation(math.pi/2, 4, 'X'); mats = {}
    def show(ps, M):
        for bm, mat in ps:
            me = bpy.data.meshes.new('m'); bm.to_mesh(me); o = bpy.data.objects.new('m', me); bpy.context.collection.objects.link(o); o.matrix_world = turn @ M
            for p in me.polygons: p.use_smooth = True
            me.set_sharp_from_angle(angle=math.radians(38)); m = mats.get(mat)
            if not m:
                m = mats[mat] = bpy.data.materials.new(str(mat)); m.use_nodes = True; q = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); q.inputs['Base Color'].default_value = (*COL.get(mat, (1,.5,.05)), 1); q.inputs['Roughness'].default_value = .3
            me.materials.append(m)
    show(CARP, Matrix()); [show(WHEEL, Matrix.Translation((s*.66,WY,z))) for s in S for z in (-WZ, WZ)]
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.35,.45,.6,1)
    L = bpy.data.lights.new('s', 'SUN'); L.energy = 4; lo = bpy.data.objects.new('s', L); lo.rotation_euler = (.7,.4,.6); bpy.context.collection.objects.link(lo)
    bpy.ops.mesh.primitive_plane_add(size=30); sc.render.engine = 'CYCLES'; sc.cycles.samples = 24; sc.render.resolution_x, sc.render.resolution_y = 760, 560
    for k, (e, t) in enumerate([((3.2,-3.9,2.6),(0,0,.75)), ((-2.6,4.8,1.6),(0,.3,.75)), ((0,-6,3.2),(0,0,.7))]):          # Blender axes: y = -z of the game
        cd = bpy.data.cameras.new('c'); cd.lens = 42; co = bpy.data.objects.new('c', cd); bpy.context.collection.objects.link(co); co.location = e; co.rotation_euler = (Vector(t)-Vector(e)).to_track_quat('-Z','Y').to_euler(); sc.camera = co
        sc.render.filepath = args[1].replace('.png', f'{k}.png'); bpy.ops.render.render(write_still=True)
