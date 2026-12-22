# Tests on explicit families.  e_k = local density; partial sums S_K of the coefficient side of the sum rule.
import numpy as np
from common import *
np.set_printoptions(linewidth=170,precision=5)

def local_density(A,p,q):
    S=H_partial(A,p,q); return np.diff(np.concatenate([[0.0],S]))

def E_const(A,p,q):
    Phi,a=phi_a(A); r=-a*np.log(p)-free_diag(Phi)
    for k,c in enumerate(Phi):
        if c==0: continue
        for j in range(k//2+1):
            r=r+c*comb(k,2*j)*comb(2*j,j)*p**(2*j)*q**(k-2*j)
    return r

def slope(e,n1,n2,w=200):
    a=np.mean(e[n1-w:n1+w]); b=np.mean(e[n2-w:n2+w]); return np.log(b/a)/np.log(n2/n1)

n=np.arange(1,300001,dtype=float)

def main():
    edge4=pmul([4,0,-1],[4,0,-1]); W24=pmul([-2,1],[-2,1],[2,1],[2,1],[2,1],[2,1]); Wx4=[0,0,0,0,1.0]; W424=pmul(Wx4,edge4)
    print('Theorem 1, power families: slope of the local density, predicted -gamma*(mu+2) of the active edge')
    g=0.23
    for name,A,dirs in (('(4-x^2)^2',edge4,[(1,0,4),(0,1,4),(.5,1,4),(.5,-1,4)]),
                        ('(x-2)^2(x+2)^4',W24,[(.5,-1,6),(.5,1,4),(1,0,4)]),
                        ('x^4',Wx4,[(1,0,2),(.5,1,2)]),
                        ('x^4(4-x^2)^2',W424,[(1,0,4),(0,1,4)])):
        for (cp,cq,ex) in dirs:
            p=1+0.3*cp*n**-g; q=0.3*cq*n**-g; e=local_density(A,p,q)
            print(f'  {name:16s} (p-1,q)=0.3*({cp},{cq}) n^-{g}: slope {slope(e,3000,200000):8.4f}  predicted {-g*ex:8.4f}')

    print('Theorem 1, slowly oscillating loops p-1=.15 n^-g cos(n^b), q=.3 n^-g sin(n^b), g=.3,b=.7: sum|Dx|^2 converges, sum of loop areas diverges')
    g,b=.3,.7
    p=1+.15*n**-g*np.cos(n**b); q=.3*n**-g*np.sin(n**b)
    for name,A in (('1',[1.0]),('x^4',Wx4),('(4-x^2)^2',edge4),('(x-2)^2(x+2)^4',W24)):
        S=H_partial(A,p,q); pb=(p[:-1]+p[1:])/2 
        # site k (0-based) has bonds p[k],p[k+1]
        ES=np.cumsum(E_const(A,pb,q[:-1])); K=[1000,3000,10000,30000,100000,290000]
        print(f'  {name:16s} S_K        ',np.array([S[k] for k in K])); print(f'  {"":16s} S_K-sum E   ',np.array([S[k]-ES[k] for k in K]))
    print('  loop area sum up to K:',np.array([np.sum(.5*(.15*.3)*b*n[:k]**(b-1-2*g)) for k in K]),' sum |Dx|^2:',np.array([np.sum(np.diff(p[:k])**2+np.diff(q[:k])**2) for k in K]))

    print('Theorem 2(b): p = 1+(-1)^n .3 n^-g, q=0, slope predicted -g*(mu_0+2)')
    for name,A,mu0 in (('x^4(4-x^2)^2',W424,4),('x^2(4-x^2)^2',pmul([0,0,1.0],edge4),2),('x^2(4-x^2)^4',pmul([0,0,1.0],edge4,edge4),2)):
        g=.15; p=1+.3*(-1)**n*n**-g; e=local_density(A,p,0*n); print(f'  {name:16s} slope {slope(e,3000,200000):8.4f} predicted {-g*(mu0+2):8.4f}')


if __name__=='__main__': main()
