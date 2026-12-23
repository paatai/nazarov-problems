# Curated by Paata Ivanisvili
# (1) floating point value of the best bound from Lemma 5.2 against lower_table.txt; (2) admissible polygons (all conditions of Lemma 2.1 in the plane) against the table
from own_planar import *
def LamV(p,q):
    d=q-p; sm=np.abs(d)<1e-7*p; return np.where(sm,2/(p+q),np.log(q/p)/np.where(sm,1,d))
def best(r0,nh=121,na=161):
    hmin=max(.577,mD(r0)); hmax=min(M0,math.sqrt(PI**2/4-r0*r0)); out=9; ah=None
    for h in np.linspace(hmin,hmax,nh):
        M=max(Mh(h),r0,h); c=math.hypot(r0,h); al=np.linspace(1e-4,PI/2,6001); Z,Y=M*np.cos(al),M*np.sin(al); ok=(Y<=h*(1+Z/r0)+1e-12)&(Y>=h*(Z/r0-1)-1e-12); al=al[ok]; lam=2.
        if len(al):
            g=np.linspace(al[0],al[-1],na); A,B=np.meshgrid(g,g,indexing='ij'); k=A<=B+1e-15; A,B=A[k],B[k]; Ya,Yb=M*np.sin(A),M*np.sin(B); G=r0*np.log(Ya/h)+M*M*np.sin(B-A)*LamV(Ya,Yb)+M*np.cos(B)*h*LamV(Yb,np.full_like(Yb,h)); e=np.hypot(M*np.cos(A)-r0,Ya)+2*M*np.sin((B-A)/2)+np.hypot(M*np.cos(B),Yb-h)-c
            t=e>1e-9; lam=min(2.,(G[t]/e[t]).min()) if t.any() else 2.
        v=2*r0*math.log(h/(2*r0))+lam*(PI-2*c)
        if v<out: out=v; ah=(h,lam)
    return out,ah
if __name__=='__main__':
    mn=9
    for i in range(127):
        for f in (0,.5,1):
            r0=min(max(tab[i,0]+f*(tab[i,1]-tab[i,0]),.577),M0-1e-9); v,ah=best(r0); d=v-(tab[i,3]+tab[i,4]*(r0-tab[i,2]))
            if d<mn: mn=d; at=(r0,)+ah
            if f==.5 and i%14==0: print('rho0 %.3f  best bound %.4f  table %.4f  (h %.3f lambda %.3f)'%(r0,v,tab[i,3]+tab[i,4]*(r0-tab[i,2]),*ah))
    print('smallest (best bound of Lemma 5.2 - table) = %.4f at rho0 %.3f h %.3f lambda %.3f'%((mn,)+at))
