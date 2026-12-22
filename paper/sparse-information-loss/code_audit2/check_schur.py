# Lemma 5.2: sup_x int theta_j(x,y) dy / kappa for n = 1 (exact recursion over the tree, random and adversarial points x).
import math, random
random.seed(7)
def cells(a,l,N,r):
    q=a+l/2; out=[]
    for i in range(1,N):
        s=l*2.0**-(r+i); m=2**(r-1)
        for z in range(m): out.append((q-l*2.0**-i+z*s,s)); out.append((q+l*2.0**-(i+1)+z*s,s))
    return out
def theta(x,j,N,r,om):
    omt=lambda t: om(min(2*t,0.5)); eps=2.0**-(N-1)
    # returns the exact contribution of S_i's cells P with x not in P by the bound of the proof is NOT used: the sum over
    # descendants of P is replaced by an exact recursion only for the nearest ones, and by its upper value (3 x) far away.
    def rec(a,l,d):   # integral over the cells of the cubes of generation d below (a,l) (d=0: cells of this cube)
        tot=0.0
        for (b,s) in cells(a,l,N,r):
            c=b+s/2
            if d==0:
                D=abs(x-c)
                if D>=s: tot+=s*omt(s/D)/D
            else:
                pb,ps=b+s/4,s/4; D=abs(x-(pb+ps/2))
                if D<4*s: tot+=rec(pb,ps,d-1)
                else: # all descendants have the relative size at most 2^{-r-1} ps/D
                    tot+=ps*(1-eps)**1*4.0**-(d-1)*omt(2.0**(-r-1)*ps/D*2)/ (D-ps)
        return tot
    return rec(0.0,1.0,j)
for name,om in [('t',lambda t:t),('t^{1/4}/4',lambda t:t**0.25/4),('1/(2 log^2(e/t))',lambda t:1/(2*math.log(math.e/t)**2)),('1/log(e/t) (not Dini)',lambda t:1/math.log(math.e/t))]:
    for N,r in [(4,4),(8,4),(16,4),(16,8),(32,5)]:
        kap=1+N*om(2.0**(3-r)); best=[]
        for j in (0,1,2):
            m=0
            for t in range(40):
                x=random.random() if t%2 else 0.5+random.choice([-1,1])*2.0**-random.uniform(1,N+2)
                m=max(m,theta(x,j,N,r,om)/kap)
            best.append(m)
        print('omega=%-22s N=%2d r=%d kappa=%6.2f  sup/kappa for j=0,1,2: %s'%(name,N,r,kap,' '.join('%.2f'%b for b in best)),flush=True)
