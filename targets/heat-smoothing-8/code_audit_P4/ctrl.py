# Curated by Paata Ivanisvili
from full3 import job
from multiprocessing import Pool
if __name__=="__main__":
    J=[('rad',12,1.5,1,.5,3.,.002,1),('rad',40,1.5,1,.5,3.,.002,1),('rad',40,1.5,1,.8,3.,.002,1),('rad',40,1.25,1,.2,3.,.002,1),('rad',12,1.5,2,.3,1.,.002,1),('rad',40,1.5,2,.3,1.,.002,1),('rad',40,1.35,4,.1,1.,.002,1),('rad',40,1.5,2,3.,1.2,.002,1)]
    with Pool(8) as P:
        for a,b in P.map(job,J,chunksize=1): print("control r=%.2f k=%d c=%g lambda=%g n=%d: min (log J)''/scale = %.3g"%(a[2],a[3],a[4],a[5],a[1],b))
