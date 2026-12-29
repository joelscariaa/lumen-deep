"""Packs a file written by build_angler.py or build_car.py into the text that index.html embeds.
Run: python tools/pack_model.py angler.bin index.html [ANGLER|CAR|WHEEL]     (swaps that constant in place)
Positions and indices are stored as differences between neighbours, then deflated."""
import base64, re, struct, sys, zlib
import numpy as np

b = open(sys.argv[1], 'rb').read()
n, m = struct.unpack('<II', b[:8])
o, out = 8, [b[:8]]

def delta(a):
    d = np.diff(np.concatenate([[0], a.astype(np.int64)])).astype(np.int64) & 65535
    return (d & 255).astype('u1').tobytes() + (d >> 8).astype('u1').tobytes()

for _ in range(3):                                   # x, y, z
    out.append(delta(np.frombuffer(b, '<i2', n, o))); o += 2*n
out.append(b[o:o + 5*n]); o += 5*n                   # normal xyz, occlusion, material + part
out.append(delta(np.frombuffer(b, '<u2', m, o)))     # triangles
text = base64.b64encode(zlib.compress(b''.join(out), 9)).decode()

page = open(sys.argv[2], encoding='utf8', newline='').read()
name = sys.argv[3] if len(sys.argv) > 3 else 'ANGLER'
new, hits = re.subn(r"(\b" + name + r"\s*=\s*')[A-Za-z0-9+/=]+(')", lambda k: k[1] + text + k[2], page)
assert hits == 1, f'expected one {name} constant, found {hits}'
open(sys.argv[2], 'w', encoding='utf8', newline='').write(new)
print(f'{n} points, {m//3} triangles, {len(text)} characters')
