# Curated by Paata Ivanisvili
import own_verify_p4 as V, struct, numpy as np
def read_cells(fn, want):
    f = open(fn, 'rb'); rd = lambda k: struct.unpack('<%dd' % k, f.read(8*k)); out = []; cur = None
    while len(out) < want:
        t = f.read(1)
        if t in (b'', b'Z'): break
        if t == b'C': h = rd(12); cur = [h, []]
        elif t == b'N': d = rd(4); n = int(d[3]); st = V.ST.setdefault(n, None) or V.ST.update({n: V.Struct(n)}) or V.ST[n]; cur[1].append((d[:3], np.frombuffer(f.read(8*st.N*4), dtype='<f8').copy()))
        elif t == b'E': out.append(cur)
    return out
