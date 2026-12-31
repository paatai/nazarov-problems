# Curated by Paata Ivanisvili
"""Test of Part 3 of verify_fd.py: the expansion (4.2) and its error bound against the direct evaluation of Phi with Gamma functions at random points z with |z|>=R1, Re z>=-1/2.
usage: test_fd4.py file.json R1 1 J"""
import sys, random
src=open('verify_fd.py').read()
src=src.replace("    cache={}\n","    return G,nc,NE,DEG,e00,lead,err\n    cache={}\n",1).replace("if __name__=='__main__':","if False:")
exec(compile(src,'verify_fd_mod','exec'))
from flint import ctx
G,nc,NE,DEG,e00,lead,err=part3()
ctx.prec=1200
def con(l,k,i):                      # l an arb
    r=A_(conn_num(k,i))*(l+A_(lam+k-2*i))
    for q in range(2*k-2*i): r*=l+A_(2*lam+q)
    for q in range(2*i): r*=l-q
    for q in range(k+1): r/=l+A_(lam-i+q)
    return r
CO=[(k,u,v,A_(b)*arb(-4)**k*A_(rf(Fr(d-1,2),k))*A_(Delta+k-u-v).gamma()*A_(u+v-1).rgamma()) for (k,u,v),b in beta.items() if not ((u+v).denominator==1 and u+v<=1)]
def direct(x,eta):                   # Phi
    z=acb(x,eta); zb=acb(x,-eta); l=2*x+1; lg0=(z-K).lgamma(); lg1=(zb+acb(A_(Delta+K))).lgamma(); g={}
    def gg(k,i,u):
        if (k-i,i,u) not in g: g[(k-i,i,u)]=((z+acb(A_(u-i))).lgamma()-(zb+acb(A_(Delta+k-i-u))).lgamma()-lg0+lg1).exp()
        return g[(k-i,i,u)]
    S=arb(0)
    for k,u,v,c in CO:
        for i in range(k+1): S+=c*con(l,k,i)*(gg(k,i,v).conjugate()*gg(k,i,u)).imag
    P=arb(1)
    for j in range(-K,K+1): P*=l+A_(lam+j)
    return S*P/eta/(arb.pi().sqrt() if d%2 else 1)
random.seed(4); worst=0
for t in range(40):
    r=arb(R1*10**random.choice([0.0,0.001,random.uniform(0,3)])); c=random.choice([random.uniform(0,1),random.uniform(-0.5,5)/float(r),0.0,1-10**random.uniform(-9,-1)]); c=max(c,-0.5/float(r)); c=arb(c)
    x=r*c; eta=r*(1-c*c).sqrt(); D_=direct(x,eta)*r**(e00-DEG)/arb(lead); eps=1/r; S=arb(0); pc=arb(1)
    for i in range(nc):
        pe=pc
        for e in range(NE): S+=G[i,e]*pe; pe*=eps
        pc*=c
    q=abs(D_-S)/err; q=float(q.upper()); worst=max(worst,q); assert D_>0
    if t<6: print(f"r={float(r):.4g} c={float(c):.3g}: direct {float(D_.mid()):.6e}, expansion {float(S.mid()):.6e}, difference/bound {q:.2e}")
print(f"(s,d)=({s},{d}): 40 points, largest |difference|/(error bound) = {worst:.2e}")
