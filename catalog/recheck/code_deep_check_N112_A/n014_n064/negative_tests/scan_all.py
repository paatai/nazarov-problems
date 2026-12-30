# Curated by Paata Ivanisvili
# Scan of certificate files for every input whose range must be tested: orders kB,kL,k integers >= 1; 0 < B < 1; 0 < L_r < 1 (or none in ax); 0 < xi < 1; 0 < b1 <= 3; no fields mu, mm; only known field names; signs of w in lat, wu, zl, tr, t2, pb, cap, sg.
# usage: python3 scan_all.py folder [folder ...]
import sys, glob, json, lzma, collections
F=lambda s: float(s) if '/' not in str(s) else float(s.split('/')[0])/float(s.split('/')[1])
tot=collections.Counter(); bad=[]; rg={}
def R(nm,x): a,b=rg.get(nm,(9e99,-9e99)); rg[nm]=(min(a,x),max(b,x)); return x
names=collections.Counter(); recs=collections.Counter()
for d in sys.argv[1:]:
    for f in sorted(z for p in ('certs','pre') for z in glob.glob(d+'/**/n*_%s.jsonl*'%p,recursive=True)):
        n=int(f.split('/')[-1].split('_')[0][1:])
        for i,l in enumerate(lzma.open(f,'rt') if f.endswith('.xz') else open(f)):
            if not l.strip(): continue
            c=json.loads(l); tot['pre' if '_pre' in f else c['type']]+=1; recs[n]+='_pre' not in f; P=c.get('passes') or [c]
            def B_(t,*z): bad.append((n,i,t)+z)
            for z in [c]+(c.get('passes') or []):
                names.update(z.keys())
                if 'mu' in z or 'mm' in z: B_('mu')
                if z['n']!=n: B_('n')
            for p in P:
                for q in p.get('lat',[]): (0<R('xi',F(q[2]))<1 and F(q[3])>=0) or B_('lat',q)
                for q in p.get('zl',[]): (0<F(q[1])<1 and F(q[2])>=0) or B_('zl',q)
                for q in p.get('cap',[]): (0<R('b1',F(q[1]))<=3 and F(q[2])>=0) or B_('cap',q)
                for k in ('wu','tr','t2','pb','sg'):
                    for q in p.get(k,[]): F(q[-1])>=0 or B_(k,q)
                gm=bool(p.get('gm'))
                for nm in ('ax','lx'):
                    if p.get(nm):
                        a=p[nm]; B,Lr,ks=(a[0],a[1],[a[2],a[3]]) if gm else (a[1],a[2],[a[0]])
                        (0<R('B '+nm,F(B))<1) or B_(nm+' B',a); (Lr is None and nm=='ax') or 0<R('L_r '+nm,F(Lr))<1 or B_(nm+' Lr',a)
                        for k in ks: (k is None and nm=='ax') or (type(k) is int and R('order',k)>=1) or B_(nm+' order',a)
                if c.get('type')=='ball' and not gm and 'local' in c: lo=c['local']; (0<R('B local',F(lo['B']))<1 and 0<R('L local',F(lo['L']))<1 and int(lo['k'])>=1) or B_('local',lo)
print('records:',dict(tot),'dimensions:',len(recs),'leaves:',sum(recs.values())); print('ranges:',{k:tuple(round(z,5) for z in v) for k,v in sorted(rg.items())}); print('field names:',sorted(names)); print('VIOLATIONS:',len(bad),bad[:8])
