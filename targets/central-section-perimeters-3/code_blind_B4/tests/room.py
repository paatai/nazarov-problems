import numpy as np, certf as cf
bins=[]; f=open('delta_table.txt'); nb,nk,da=f.readline().split(); nb,nk,da=int(nb),int(nk),float(da)
for i in range(nb): r=list(map(float,f.readline().split())); bins.append((r,np.array(list(map(float,f.readline().split())))))
R1=np.array([b[0][1] for b in bins])
def delta(r,x):
    h,LD=bins[min(np.searchsorted(R1,r),nb-1)]; return np.maximum(h[5]*np.pi-2*r*np.interp(np.abs(x*cf.C),np.arange(nk)*da,LD)-h[3]-h[4]*(r-h[2]),0)
cf.delta=delta; z=np.load('zf2.npy'); pts=[]
for h,_ in bins:
    for r in (h[0]+1e-6,h[2],h[1]-1e-6):
        for x in np.r_[.01,np.linspace(.03,1,24)*h[6]]:
            if x<=h[6]: pts.append((r,x))
v=cf.values(z,pts); print(len(pts)); 
for k,n in ((2,'L0/X'),(3,'L1/X'),(5,'L2/X')): i=v[:,k].argmin(); print(n,'min %.4f at rho %.4f x %.3f'%(v[i,k],v[i,0],v[i,1]))
v=cf.values(z,pts,shift=.02); print('shift .02:',v[:,2].min(),v[:,3].min(),v[:,5].min())
