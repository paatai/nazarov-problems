# Curated by Paata Ivanisvili
"""Test of Part 2 of verify_fd.py: the function eta*Phi_l*Den (centre values of the Taylor models) against the direct evaluation with Gamma functions. usage: test_fd5.py file.json R1 1 J"""
import sys, random
src=open('verify_fd.py').read()
key="    top=Fr(int(float(top2)**.5*1000)+2,1000)"
assert key in src
src=src.replace(key,"    if TEST: return low,isc,D2,sing\n"+key,1).replace("if __name__=='__main__':","if False:")
TEST=True
exec(compile(src,'verify_fd_mod','exec'))
random.seed(9); worst=0
CO=[(k,u,v,A_(b)*arb(-4)**k*A_(rf(Fr(d-1,2),k))*A_(Delta+k-u-v).gamma()*A_(u+v-1).rgamma()) for (k,u,v),b in beta.items() if not ((u+v).denominator==1 and u+v<=1)]
for t in range(40):
    l=random.choice([0,1,2,3,4,5,6,8,9,20,33,64,150,301,2*R1-20]); low,isc,D2,sing=line(l); x=Fr(l-1,2); mx=(R1*R1-float(x)**2)**.5; e=Fr(int(1000*mx*random.random()**3)+20,1000)
    ctx.prec=260; L,val=low(e-Fr(1,10**6),e+Fr(1,10**6)); ctx.prec=1200; eta=A_(e); z=acb(A_(x),eta); zb=acb(A_(x),-eta); lg0=(z-K).lgamma(); lg1=(zb+acb(A_(Delta+K))).lgamma(); S=arb(0)
    gg=lambda k,i,u: ((z+acb(A_(u-i))).lgamma()-(zb+acb(A_(Delta+k-i-u))).lgamma()-lg0+lg1).exp()
    for k,u,v,c in CO:
        for i in range(k+1):
            if 2*i<=l: S+=c*A_(conn(l,k,i))*(gg(k,i,v).conjugate()*gg(k,i,u)).imag
    S=S/(arb.pi().sqrt() if d%2 else 1)*D2(q_(e*e))*isc; r=abs(S/val-1); r=float(r.upper()); worst=max(worst,r); ctx.prec=260
print(f"(s,d)=({s},{d}): 40 random (l,eta): largest relative difference {worst:.2e}")
