"""(5.1) of Grimmett-Marstrand quoted "for all x, m": the smallest box D(x,m) around B(0,m) and B(x,m), x = n e_1, m fixed.
If one cross-section between 0 and x is closed, 0 and x are not joined in D.  Exact lower bound for the probability that some
of the n-1 inner cross-sections is completely closed, q = 1-p, and the bound theta^2 for both sites in the infinite cluster."""
for d,p,m in [(3,.5,1),(3,.5,2),(3,.7,1)]:
    q=(1-p)**((2*m+1)**(d-1))
    for n in (120*m,10**3,10**6,10**9,10**12): print("d=%d p=%.1f m=%d |x|=%.0e  P(some closed cross-section)=%.4g"%(d,p,m,n,1-(1-q)**(n-1) if q>1e-12 else -__import__('math').expm1(-(n-1)*q)))
