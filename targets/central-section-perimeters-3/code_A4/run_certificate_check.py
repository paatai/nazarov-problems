# Curated by Paata Ivanisvili
# evaluates the inequalities (Q0), (Q1), (Q2) of NOTE_A4.md on a fine grid for the stored certificate; planar bounds weakened by EU, EO
from a4_lib import *
EU,EO=.02,.04
T=np.loadtxt('lower_table.txt'); ys,Lo=T[:,0],T[:,1]; XS=np.linspace(0,2.0,81)
TAB=up_table(XS,lams=np.linspace(.8,2.8,41),zes=np.linspace(-.8,.8,17)); LL=np.array([l for l,_ in TAB]); EL=np.array([e for _,e in TAB])
def box(y,X,psi):
    x=np.sqrt(X)*np.abs(np.cos(psi)); r0=np.exp(y); e=np.array([np.interp(x,XS,EL[k]) for k in range(len(LL))]); u=(LL[:,None]*np.pi+r0*e).min(0)
    return u+EU,np.full(len(psi),np.interp(y,ys,Lo)-EO)
if __name__=="__main__":
    x=np.loadtxt('certificate.txt'); b=Bas(dh=3,gj=4,pj=3,ej=3); ny,nx=61,33
    P=[(y,max(X,1e-3)) for y in np.linspace(np.log(MU),np.log(M),ny) for X in (np.exp(2*y)/MU**2-1+1e-3)*np.linspace(0,1,nx)**1.5]
    mg=margins(b,x,P,box,N=96,nb=60); i=mg.argmin(0)
    print('grid',ny,'x',nx,', 60 directions, 96 nodes in phi; planar bounds weakened by',EU,EO)
    for k,lab in enumerate(('Q0','Q1','Q2')): print(lab,'minimum',round(mg[i[k],k],5),'at rho=%.3f X=%.3f'%(np.exp(P[i[k]][0]),P[i[k]][1]))
