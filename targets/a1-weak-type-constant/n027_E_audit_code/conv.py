# Curated by Paata Ivanisvili
# test of the Claim in the converse: g(a,b) >= -lambda(b)(b-a) for b>c, a>=A(b), with phi from the taut string; and of rho = lim -g(a,C)/(C-a)
import numpy as np
for fn,Q in (("g1.2.bin",1.2),("g1.5.bin",1.5),("g2.bin",2.),("g3.bin",3.),("g4.bin",4.)):
    f=open(fn,'rb'); n=int(np.fromfile(f,np.int32,1)[0]); x=np.fromfile(f,float,n); g=np.fromfile(f,float,n*n).reshape(n,n)
    P=np.load(fn+'.phi.npy'); t=P[:,0]; ph=P[:,1]; sg=P[:,2]; q=P[:,3]; c=t[-1]+ph[-1]**2/sg[-1]
    out=[]; mn=1e9
    for j in range(n):
        b=x[j]
        if b<=c+1e-9: continue
        r=ph/(b-t); k=len(r)-1-np.argmax(r[::-1]); qb=r[k]; lam=sg[k]-qb*qb*(b-t[k]); i=np.arange(n)[(x>=t[k]-1e-12)&(x<=b)]; d=g[i,j]+lam*(b-x[i]); mn=min(mn,d.min()); out.append((round(b,3),round(t[k],3),round(lam,5),float('%.1e'%d.min()),float('%.1e'%d.max())))
    iC=np.argmin(abs(x-c)); s=[(float('%.1e'%(c-x[i])),float('%.4f'%(-g[i,iC]/(x[iC]-x[i])))) for i in range(iC-40,iC-1,5) if i>0]
    print(fn,"min over b>c of g+lambda(b-a): %.1e"%mn); print("   (b,A,lambda,min,max):",out[::max(1,len(out)//6)]); print("   (C-a, -g(a,C)/(C-a)):",s)
