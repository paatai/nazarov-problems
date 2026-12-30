# Curated by Paata Ivanisvili
# LP test: (1) Prop. 13.17, block G_1=(0,1)^2 with needles (B1),(B2): value k1, and value k2 if only non-crossing needles are allowed.
# (2) one-dimensional check of Theorem 13.1 with a density that blows up at C and with an atom.
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
def block(d,N,mode):
    c=(1-d)/2; nc=round(c*N); assert abs(nc-c*N)<1e-9
    rows=[];
    for i in range(nc):
        for k in range(1,N+1):
            if mode!='V' or k<=nc: rows.append(([i*N+j for j in range(k)],d*k))       # horizontal, height i
            if mode!='H' or k<=nc: rows.append(([j*N+i for j in range(k)],d*k))       # vertical, abscissa i
    A=lil_matrix((len(rows),N*N)); b=np.zeros(len(rows))
    for r,(ix,v) in enumerate(rows): A[r,ix]=1; b[r]=v
    res=linprog(-np.ones(N*N)/N**2,A_ub=A.tocsr(),b_ub=b,bounds=(0,1),method='highs'); return -res.fun
for d,N in ((.5,40),(.2,40),(.8,40)):
    c=(1-d)/2; print('delta',d,'LP all: %.6f k1=%.6f | LP without long (B2): %.6f  k2=%.6f'%(block(d,N,'A'),(1-c)**2+2*d*c,block(d,N,'H'),1-c+d*c))
# (2) K=[0,1], C=[0,1/2], F={(1/2,z)}; mu|_G = c/sqrt(y-1/2) dy + atom at 3/4.  B may contain the atom at no cost, the rest gives delta*mass.
d=.3; N=2000; y=(np.arange(N)+.5)/N/2; dens=1/np.sqrt(y); dens/=dens.sum(); atom=.4
ub=lambda k:d*(k+1)
A=np.tril(np.ones((400,400))); yy=(np.arange(400)+.5)/800; m=(np.sqrt(np.arange(1,401))-np.sqrt(np.arange(400)))/20
res=linprog(-m,A_ub=A,b_ub=d*np.arange(1,401),bounds=(0,1),method='highs')
print('1D: sup of beta-mass, density part: %.5f (predicted delta=%.2f); with an atom of mass %.1f the sup is delta*(density mass)+atom, nu_0=atom'%(-res.fun,d,atom))
