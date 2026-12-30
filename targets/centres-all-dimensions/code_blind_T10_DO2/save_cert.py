# Curated by Paata Ivanisvili
"""Recompute every certificate of the coverings and store the integer factors L (entries * 2^44) in certificates.npz."""
import json, sys, numpy as np, os
os.environ.setdefault('OMP_NUM_THREADS','1')
from fractions import Fraction as Fr
from multiprocessing import Pool
from cert import SC
import cert3
def job(a):
    d,dl,k,ce=a
    U,R=cert3.bound(d,Fr(dl),k,ce)
    return a,[np.array([[int(round(t*SC)) for t in row] for row in L.tolist()],dtype=np.int64) for L in R.fac],float(U)
if __name__=='__main__':
    jobs=set()
    J=json.load(open('cover_5_48.json'))
    for d in J:
        for o in J[d]['chain']: jobs.add((int(d),o[0],o[2],o[3]))
    J=json.load(open('cover_4.json'))
    for s in J:
        for o in J[s]['chain']: jobs.add((4,o[0],o[2],o[3]))
    jobs=sorted(jobs,key=lambda a:(-a[2],-a[3],a[0])); store={}; meta=[]
    with Pool(8) as p:
        for i,(a,F,U) in enumerate(p.imap(job,jobs)):
            meta.append((a[0],a[1],a[2],a[3],len(F),U))
            for b,L in enumerate(F): store['c%d_b%d'%(i,b)]=L
    np.savez_compressed('certificates.npz',**store); json.dump(meta,open('certificates_index.json','w'),indent=0)
    print(len(meta),os.path.getsize('certificates.npz'))
