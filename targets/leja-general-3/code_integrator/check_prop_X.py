# Curated by Paata Ivanisvili
# N162, target leja-general-3, integrator: check of Proposition X of audit_hostile_B6.md (Section 7): a tau-Leja sequence of the circle with crowds.
# One generation m -> 2m: the 2m-th roots of 1 that are not m-th roots are visited in the order D, slips, rest (steps 1 to 3 there).
# Output: is the crowd equal to the set of the 2q slips; largest deficit max_S U_S - U_S(chosen point) in steps 1, 2, 3; true tau = min |w_n(x_n)| / max_T |w_n|
# (maximum on a grid with 8m points and at the node; only for m <= 2^13).  Double precision; evidence only.
import numpy as np, sys
def run(p,q,width):
    m=2**p; k=np.arange(m); G=np.zeros(m); G[1:]=-np.log(2*np.sin(np.pi*k[1:]/m))
    L=int(m*width/(2*q-1)); L+=(L%2==0); s=[5+i*L for i in range(2*q)]                 # slips, odd differences, in an arc of measure about `width'
    D=[x%m for i in range(2*q) for x in range(s[i]+2, s[i+1] if i+1<2*q else s[0]+m, 2)]
    alive=np.ones(m,bool); U=np.full(m,G.sum()); order=[]; deficit=[0.,0.,0.]
    G2=np.concatenate([G,G])
    def remove(cand,step):
        cand=np.array(cand)
        while len(cand):
            j=np.argmax(U[cand]); b=cand[j]; deficit[step]=max(deficit[step],U[alive].max()-U[b]); alive[b]=False
            U[:]-=G2[(m-b)%m:(m-b)%m+m]; order.append(int(b)); cand=np.delete(cand,j)
    remove(D,0); remove(s,1); remove(np.where(alive)[0],2)
    crowd=sorted(order[len(D):len(D)+2*q])==sorted(s); tau=None
    if p<=13:
        zeta=np.exp(1j*np.pi*(2*np.array(order)+1)/m); z=np.exp(2j*np.pi*(np.arange(8*m)+.5)/(8*m)); lw=np.log(np.abs(z**m-1)); tau=9.
        for i in range(m):
            own=np.log(2.)+(np.log(np.abs(zeta[i]-zeta[:i])).sum() if i else 0.); tau=min(tau,own-max(lw.max(),own)); lw+=np.log(np.abs(z-zeta[i]))
        tau=np.exp(tau)
    print(f"m=2^{p} q={q}: arc of the crowd has measure {(s[-1]-s[0]+1)/m:.4f}; 2q={2*q} consecutive nodes are the slips: {crowd}; deficits in steps 1,2,3: "+", ".join(f"{x:.3f}" for x in deficit)+(f"; true tau {tau:.3f}" if tau else ""),flush=True)
for a in ([(10,1,.06),(12,1,.06),(12,2,.06),(13,2,.06),(15,3,.12),(16,3,.12)] if len(sys.argv)<2 else [eval(sys.argv[1])]): run(*a)
