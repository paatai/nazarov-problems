# Curated by Paata Ivanisvili
import sympy as sp, numpy as np, math
# (1) cigar soliton: metric ds^2+h(s)^2 dth^2, h=tanh s, weight e^{-phi}, phi=-2 log cosh s.  Ric+Hess phi = 0 in both directions; radial generator = 4 x radial Laplacian of the hyperbolic plane (t=2s)
s=sp.symbols('s',positive=True);h=sp.tanh(s);phi=-2*sp.log(sp.cosh(s));K=-sp.diff(h,s,2)/h
print('Ric_inf radial, angular:',sp.simplify((K+sp.diff(phi,s,2)).rewrite(sp.exp)),sp.simplify((K+sp.diff(phi,s)*sp.diff(h,s)/h).rewrite(sp.exp)))
print('radial drift h\'/h-phi\' - 2 coth 2s =',sp.simplify((sp.diff(h,s)/h-sp.diff(phi,s)-2*sp.coth(2*s)).rewrite(sp.exp)))
# (2) A's identities on an ARBITRARY reversible chain (random weights): f_a eigenfunctions, V=f^2, X^(j) = spectral projection
rng=np.random.default_rng(1);n=7;w=rng.random((n,n));w=w+w.T;np.fill_diagonal(w,0);pi=rng.random(n);pi/=pi.sum();Nn=(np.diag(w.sum(1))-w)/pi[:,None];D=np.diag(np.sqrt(pi));ev,U=np.linalg.eigh(D @ Nn @ np.linalg.inv(D));F=(np.linalg.inv(D) @ U).T;E=lambda g:(pi*g).sum()
G=lambda f,g:np.array([.5*sum(w[x,y]/pi[x]*(f[y]-f[x])*(g[y]-g[x]) for y in range(n)) for x in range(n)]);co=lambda g:np.array([E(g*F[j]) for j in range(n)])
err=0
for a,b,c,d in rng.integers(0,n,size=(60,4)):
    X=co(F[a]*F[b]);Y=co(F[c]*F[d]);err=max(err,abs(E(F[a]*F[b]*G(F[c],F[d]))-sum((ev[c]+ev[d]-ev[j])/2*X[j]*Y[j] for j in range(n))))
    W=rng.normal(size=n);Wj=co(W);err=max(err,abs(E(F[a]*G(F[b],W))-sum((ev[b]-ev[a]+ev[j])/2*co(F[a]*F[b])[j]*Wj[j] for j in range(n))))
    err=max(err,abs(sum(X*Y)-sum(co(F[a]*F[c])*co(F[b]*F[d]))))
print('identities (Gamma symbol, mixing symbol, exchange) on a random reversible chain: max error %.1e'%err)
# (3) 3-regular tree: constants for p=4
p=4.;bot=(3-2*math.sqrt(2))/2;top=(3+2*math.sqrt(2))/2;k=(3-2**(1/p)-2**(1-1/p))/2
print('3-regular tree, N = sum_{i<=3}(I-E_i): spectrum [%.4f,%.4f], inf k_4 = %.4f, ratio to the top %.4f; with C=.75: %.4f'%(bot,top,k,k/top,(k+.75*bot)/top))
