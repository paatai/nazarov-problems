# Curated by Paata Ivanisvili
# Leja sequences and Lebesgue constants on: square, equilateral triangle, bent segment, Cantor set on one side of a square (alone / with the other three sides)
import numpy as np
def seg(a,b,m): # graded points on a segment (cos distribution)
    t=(1-np.cos(np.pi*np.linspace(0,1,m)))/2; return a+(b-a)*t
def poly(v,m,closed=True):
    P=[seg(v[i],v[(i+1)%len(v)],m)[:-1] for i in range(len(v) if closed else len(v)-1)]
    if not closed: P.append(np.array([v[-1]]))
    return np.concatenate(P)
def cantor(level,r=1/3):
    I=[(0.,1.)]
    for _ in range(level): I=[J for a,b in I for J in ((a,a+(b-a)*r),(b-(b-a)*r,b))]
    return np.array(sorted({x for J in I for x in J}))
def leja(Z,n,start):
    x=[start]; L=np.log(np.abs(Z-start)+1e-300); lead=[]
    for j in range(1,n):
        i=int(np.argmax(L)); x.append(Z[i]); L=L+np.log(np.abs(Z-Z[i])+1e-300)
    return np.array(x)
def lebesgue(Z,x):
    n=len(x); D=np.abs(x[:,None]-x[None,:]); np.fill_diagonal(D,1); lw=np.log(D).sum(1)   # log|w_n'(x_k)|
    out=np.zeros(len(Z)); s=np.zeros(len(Z)); LZ=np.zeros(len(Z))
    for k in range(n): LZ+=np.log(np.abs(Z-x[k])+1e-300)
    m=-1e300
    for k in range(n): out+=np.exp(LZ-np.log(np.abs(Z-x[k])+1e-300)-lw[k])
    return out.max(), LZ.max(), (LZ.max()-lw).max()
if __name__=='__main__':
    m=20001
    sq=np.array([0,1,1+1j,1j])/np.sqrt(2); tr=np.exp(2j*np.pi*np.arange(3)/3)/np.sqrt(3)
    sets={'square':poly(sq,m),'triangle':poly(tr,m),'bent 60':poly(np.array([np.exp(1j*np.pi/3),0,1]),m,False)*.9,'bent 10':poly(np.array([np.exp(1j*np.pi/18),0,1]),m,False),
          'cantor side':cantor(13)/1.0+0j,'square, one side Cantor':np.concatenate([poly(sq[[1,2,3,0]],m,False),cantor(13)*(sq[1]-sq[0])+sq[0]])}
    rng=np.random.default_rng(0)
    for nm,Z in sets.items():
        row=[]
        for st in (Z[0],Z[int(rng.integers(len(Z)))]):
            x=leja(Z,400,st)
            r=[]
            for n in (10,25,50,100,200,300,400):
                L,wn,h=lebesgue(Z,x[:n]); r.append('%d:%.1f'%(n,L))
            row.append(' '.join(r)); e=np.log(L)/np.log(400)
        print('%-24s'%nm,' | '.join(row),' last exponent log L/log n = %.2f'%e,flush=True)
