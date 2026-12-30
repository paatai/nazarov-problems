# Curated by Paata Ivanisvili
"""Compact storage of certificate files.  The file is a JSON text in which every decimal number is replaced by a sign; signs, exponents, numbers of digits and digits are stored separately (digits in base 10^k, 3.33 bits per digit).
usage:  python3 pack.py pack in.jsonl[.xz] out.pk        python3 pack.py unpack in.pk out.jsonl.xz
Values are preserved exactly (they are read as rational numbers).  The checkers verify the unpacked files; so nothing about the proof depends on this program."""
import sys, json, lzma, re, struct
NUM = re.compile(r'^(-?)(\d*)(?:\.(\d*))?(?:[eE]([-+]?\d+))?$'); BLK = 900; SIZ = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18, 20, 24, 30, 36, 42, 50, 60, 80]
def split(s):
    m = NUM.match(s)
    if not m or not (m[2] or m[3]): return None
    a = (m[2]+(m[3] or '')).lstrip('0'); e = int(m[4] or 0)-len(m[3] or '')
    if not a: return None
    b = a.rstrip('0'); e += len(a)-len(b); return (m[1] == '-', b, e) if len(b) <= 80 and -100 < e+len(b) < 100 else None
def pack(L):
    S, X, Z, D = [], bytearray(), bytearray(), []
    def walk(o):
        if isinstance(o, str):
            t = split(o)
            if t is None: return '='+o
            g, b, e = t; k = next(i for i, z in enumerate(SIZ) if z >= len(b)); D.append(b.ljust(SIZ[k], '0')); X.append(e+len(b)+100); Z.append(k); return '-' if g else '+'
        if isinstance(o, list): return [walk(z) for z in o]
        if isinstance(o, dict): return {a: walk(z) for a, z in o.items()}
        return o
    T = '\n'.join(json.dumps(walk(c), separators=(',', ':')) for c in L).encode(); d = ''.join(D); n = len(d); d = d.ljust(-(-n//BLK)*BLK, '0'); W = (len(str(10**BLK))-1)*3322//8000+2
    while 256**(W-1) > 10**BLK: W -= 1
    dg = b''.join(int(d[i:i+BLK]).to_bytes(W, 'big') for i in range(0, len(d), BLK)); xz = lambda b: lzma.compress(bytes(b), preset=9 | lzma.PRESET_EXTREME, format=lzma.FORMAT_XZ); P = [xz(T), xz(X), xz(Z), dg]
    return b'BP5PACK1'+struct.pack('>5I', *[len(p) for p in P], n)+b''.join(P)
def unpack(b):
    assert b[:8] == b'BP5PACK1'; l = struct.unpack('>5I', b[8:28]); i = 28; P = []
    for k in l[:4]: P.append(b[i:i+k]); i += k
    T, X, Z = [lzma.decompress(p) for p in P[:3]]; W = (len(str(10**BLK))-1)*3322//8000+2
    while 256**(W-1) > 10**BLK: W -= 1
    d = ''.join(str(int.from_bytes(P[3][i:i+W], 'big')).zfill(BLK) for i in range(0, l[3], W))[:l[4]]; pos = [0, 0]
    def num(g):
        k, p = pos; n = SIZ[Z[k]]; s = d[p:p+n].rstrip('0'); e = X[k]-100; pos[0] += 1; pos[1] += n             # value 0.s * 10^e
        t = s+'0'*(e-len(s)) if e >= len(s) and e <= 20 else s[:e]+'.'+s[e:] if 0 < e < len(s) else '.'+'0'*(-e)+s if -4 <= e <= 0 else '%s%se%d' % (s[0], '.'+s[1:] if len(s) > 1 else '', e-1); return ('-' if g == '-' else '')+t
    def walk(o):
        if isinstance(o, str): return o[1:] if o[0] == '=' else num(o)
        if isinstance(o, list): return [walk(z) for z in o]
        if isinstance(o, dict): return {a: walk(z) for a, z in o.items()}
        return o
    L = [walk(json.loads(z)) for z in T.decode().split('\n')]; assert pos == [len(X), len(d)]; return L
op = lambda p, m: lzma.open(p, m) if p.endswith('.xz') else open(p, m)
if __name__ == '__main__':
    if sys.argv[1] == 'pack': open(sys.argv[3], 'wb').write(pack([json.loads(z) for z in op(sys.argv[2], 'rt') if z.strip()]))
    else:
        with op(sys.argv[3], 'wt') as f: f.write('\n'.join(json.dumps(c, separators=(',', ':')) for c in unpack(open(sys.argv[2], 'rb').read()))+'\n')
