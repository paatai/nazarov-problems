# Curated by Paata Ivanisvili
# Lemma E1 on the grid; uniqueness: two different node sets; inequality (i) for the limit phi, anchors
import numpy as np
for fn,Q,C in (("g1.5.bin",1.5,3.2183),("g2.bin",2.,4.5717),("g4.bin",4.,10.6505)):
    f=open(fn,'rb'); n=int(np.fromfile(f,np.int32,1)[0]); x=np.fromfile(f,float,n); g=np.fromfile(f,float,n*n).reshape(n,n)
    iC=np.argmin(abs(x-C)); m=0
    for j in range(iC+3,n):
        b=x[j]; a=x[iC:j+1]; chord=g[iC,j]*(b-a)/(b-x[iC]); m=max(m,np.max(abs(g[iC:j+1,j]-chord)))
    # g(a,b)<=0 for b>=C ; Lemma 2(b)
    l2=max(np.max(g[:j+1,j]+0.5*(1-C/x[j])*(x[j]-x[:j+1])) for j in range(iC+1,n))
    P=np.load(fn+'.phi.npy'); t=P[:,0]; ph=P[:,1]; sg=P[:,2]; q=P[:,3]
    c=t[-1]+ph[-1]**2/sg[-1]
    def F(a):
        k=np.searchsorted(t,a,side='right')-1; return ph[k]-q[k]*(a-t[k]), sg[k]-q[k]**2*(a-t[k])
    viol=-1e9; best=[]
    for i in range(1,iC):
        p,s=F(x[i]); b=x[i:iC+1]; v=g[i,i:iC+1]-(p*p-(b-x[i])*s); viol=max(viol,v.max()); best.append((x[i],b[np.argmax(v)],v.max()))
    best=np.array(best); print(fn,"E1: max deviation from the chord %.1e ; Lemma 2(b): max excess %.1e ; (i): max(g-RHS) on nodes %.1e ; share of nodes a with contact (<1e-9): %.2f"%(m,l2,viol,np.mean(best[:,2]>-1e-9)))
    print("   a, best b, B(a)=a+phi/q :",[(round(a,2),round(b,2),round(a+F(a)[0]/q[np.searchsorted(t,a,side='right')-1],2)) for a,b,v in best[::max(1,len(best)//9)]])
