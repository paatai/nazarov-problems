# Curated by Paata Ivanisvili
# Far components: 2A(S,T) against the bound 1+|T_f|/2 of the main estimate (leading terms), and near components against 2m(S)(1+M_T).
from multiprocessing import Pool
from martin import Martin
K=(-.5,.5)
cases={"far/far same side":([K,(1.0,1.1)],[K,(1.0,1.1)]),"far/far opposite":([K,(1.0,1.1)],[K,(-1.1,-1.0)]),"far/far two":([K,(.9,1.0),(-1.3,-1.2)],[K,(.8,.88),(1.5,1.6)]),
"far .2/.2":([K,(1.0,1.2)],[K,(1.0,1.2)]),"near/near":([K,(.502,.55)],[K,(.502,.55)]),"near S, near T opposite":([K,(.502,.55)],[K,(-.55,-.502)]),"near/far":([K,(.502,.6)],[K,(1.0,1.1)])}
def job(a):
    from t_eig import slope
    n,t1,t2=a; S,T=cases[n]; s,_,_=slope(S,T,t1,t2); ms,mt=Martin(S,150),Martin(T,150); return n,t1,t2,s,ms.meas()*mt.meas(),4*ms.max()*mt.max(),2*ms.max()*mt.meas()
if __name__=="__main__":
    with Pool(8) as p: R=p.map(job,[(n,a,b) for n in cases for a,b in ((8,10),(12,16),(16,22))],chunksize=1)
    for r in R: print("%-24s t=%g..%g slope 2A~%.4f |S||T|=%.4f 4m(S)m(T)=%.4f 2m(S)|T|=%.4f"%r)
