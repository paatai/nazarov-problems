# direct growth of the three integrals at the exact-overlap slopes, independent of the dual tests
import numpy as np
def run(den, sh, lawname, w, b, start, xs_div):
    pass
def fam(case):
    # shifts as integers in units of 1/den ; weights 4*nu
    out=[]
    for a in (-1,0,1):
        for c in (-1,0,1):
            cl=3 if a==0 and c==0 else 1 if a*c==0 else 0 if a==c else 2
            if case=="A": s=3*(a+c); den=2          # u=3/2: s=1.5(a+c)
            elif case=="Bx": s=9*a+12*c; den=7       # u=9/7: i*9/7+j*12/7
            else: s=9*a+3*c; den=4                   # y recursion, U=3/4: 9/4 i + 3/4 j
            out.append((s,den,cl))
    return out
W={"nu1":(1/4,2/4,1/4,1.0),"nu0A":(3/6,3/6,2/6,2/6),"nu0B":(2/6,3/6,3/6,2/6),"nhA":(1,9/18,8/18,2/18),"nhB":(8/18,9/18,1,2/18)}
def iterate(case,law,b,start):
    """values of L^b f at nodes k/(den*4^b), |k|<=den*4^b ; f piecewise linear on integer grid /den ; start tent or one"""
    F=fam(case); den=F[0][1]
    f=np.array([max(0,1-abs(k)/den) for k in range(-den,den+1)]) if start=="tent" else np.ones(2*den+1)
    n=den
    for _ in range(b):
        N=4*n; g=np.zeros(2*N+1)
        for s,_,cl in F:
            sh=s*(n//den)        # shift in units of 1/n
            # x=k/N -> 4x+s = (k + sh)/n
            lo=max(-N,-n-sh); hi=min(N,n-sh)
            if lo<=hi: g[lo+N:hi+N+1]+=W[law][cl]*f[lo+sh+n:hi+sh+n+1]
        f=g; n=N
    return f,n
def invint(f,n,q,eps=0.1):
    a=f[:-1];c=f[1:]; h=1/n; m=int(eps*n); a=a[m:len(a)-m]; c=c[m:len(c)-m]
    if q==2: return (h/(a*c)).sum()
    if q==3: return (h*(a+c)/(2*a*a*c*c)).sum()
    if q==4: return (h*(a*a+a*c+c*c)/(3*(a*c)**3)).sum()
if __name__=="__main__":
    print("inverse moments int_{|x|<0.9} f_b^{-q}; ratios of consecutive b (certified: q=2,t=1: see below)")
    for case,name,B in (("A","t=1",10),("Bx","t=3/4",9)):
        for q in (2,3,4):
            v=[]
            for b in range(0,B+1): f,n=iterate(case,"nu1",b,"tent"); v.append(invint(f,n,q))
            print(name,"q",q,"ratios",[round(v[i+1]/v[i],4) for i in range(B)],"geometric mean of last 4",round((v[-1]/v[-5])**0.25,4),flush=True)
    for case,law0,lawh,r,name,B in (("A","nu0A","nhA",4,"t=1",10),("By","nu0B","nhB",3,"t=3/4",9)):
        v=[];mx=[];mn=[]
        for b in range(0,B+1):
            # step functions: L^b 1 at cell midpoints: use nodes average trick -> evaluate on shifted grid by doubling
            F=fam(case); den=F[0][1]; n=den*2; 
            f=np.ones(2*n)      # cells of width 1/n
            for _ in range(b):
                N=4*n; g=np.zeros(2*N)
                for s,_,cl in F:
                    sh=s*(n//den); lo=max(-N,-n-sh); hi=min(N,n-sh)
                    if lo<hi: g[lo+N:hi+N]+=W[lawh][cl]*f[lo+sh+n:hi+sh+n]
                f=g;n=N
            v.append((f**r).sum()/n)
            t,nn=iterate(case,law0,b,"tent"); x=np.arange(-nn,nn+1)/nn; mn.append((t[1:-1]/(1-abs(x[1:-1]))).min()); o,_=iterate(case,law0,b,"one"); mx.append(o.max())
        print(name,"int (L_{nu_h}^b 1)^%d ratios"%r,[round(v[i+1]/v[i],4) for i in range(B)],"| min L_{nu0}^b phi/phi",[round(z,3) for z in mn[-3:]],"max L_{nu0}^b 1",[round(z,3) for z in mx[-3:]])
