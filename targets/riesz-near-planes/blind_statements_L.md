Curated by Paata Ivanisvili

# Blind statements: light places in reflectionless measures (constructor E, Theorems L and K)

1<s<d, s not an integer, m=floor(s), k=m+1<=d, K(z)=z|z|^{-s-1}. nu>=0 on R^d is *nice* if nu(B(x,r))<=Lambda r^s for all balls (some Lambda<oo); *reflectionless* if <R^s nu,psi>=0 for all Lipschitz psi with compact support and int psi dnu=0, where <R^s nu,psi>=1/2 int int_{B_R^2}K(x-y)(psi(x)-psi(y))dnu dnu+int psi(x)int_{|y|>R}(K(x-y)-K(-y))dnu(y)dnu(x), supp psi in B_{R/2}. D(x,r)=r^{-s}nu(B(x,r)), A(x,r)=r int_{|y-x|>r}|y-x|^{-s-1}dnu(y). For z in supp nu, r>0 let nu^{z,r}=nu(z+r.)/int(1+|y-z|/r)^{-s-1}dnu(y).

**May be used without proof (Theorem N, checked twice).** There are z_0 in (0,1), C_1 depending on s, d: if nu has finite energy int int_{BxB}|x-y|^{1-s}dnu dnu on all balls B, Omega is open, phi>=0 Lipschitz with compact support in Omega, and G a Borel field with 1/2 int int_{|x-y|<=1}K(x-y).(X(x)-X(y))dnu dnu=-int G.X dnu for all Lipschitz X with compact support in Omega, then int phi^2U_r dnu<=C_1N_0r^{z_0} for 0<r<=1, U_r(x)=int_{|x-y|<=r}|x-y|^{1-s}dnu(y), N_0=int phi^2(1+U_1+|G|)dnu+int int_{|x-y|<=1}|phi(x)-phi(y)|^2|x-y|^{-s-1}dnu dnu.

**Theorem L.** There are eps_0, kappa_0>0 depending only on s, d such that: if nu is nice and reflectionless, x_0 in supp nu, r_0>0 and D(x_0,r_0)<eps_0A(x_0,r_0), then there is a set G in B(x_0,2r_0) with nu(G)>0 and D(z,t)<=C_zt^{kappa_0} for z in G, 0<t<1.

**Corollary.** If moreover int_0^1D(z,t)^2dt/t=oo for nu-almost every z, then nu(B(x,2r))<=C(s,d)nu(B(x,r)) for all x in supp nu, r>0.

**Theorem K.** (a) There is w>0 depending on s, d such that for no nice reflectionless nu, z in supp nu, r>0 the measure nu^{z,r} is w-close (in a fixed metric for weak convergence with the weight (1+|y|)^{-s-1}) to a normalized Hausdorff measure c_mH^m on an m-dimensional linear subspace. (b) If nu^{z,r} is w-close to c_kH^k on a k-dimensional linear subspace, then D(y,t)<=C_yt^{kappa_0}, 0<t<1, for all y in a set of positive nu-measure in B(z,Cr).

**Proposition (measures on planes).** Let n in {m,k}, lambda != 0 a measure on R^n with finite energies on balls, int(1+|y|)^{-s-1}dlambda<oo, which is a limit of normalized states nu_j^{z_j,r_j} of nice reflectionless measures (or simply: reflectionless in R^n). For every point z_* of supp lambda there are x_j->z_*, r_j->0 such that the normalized measures lambda^{x_j,r_j} converge to a multiple of Hausdorff measure on a linear subspace of dimension m or k.
