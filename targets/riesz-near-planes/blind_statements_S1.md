Curated by Paata Ivanisvili

# Statements for a blind check (constructor S1, density-maximum-search), without hints

Notation. K(z)=z|z|^{-s-1} on R^d; N standard Gaussian vector; P_t=heat semigroup with variance t (P_tf(x)=E f(x+t^{1/2}N)); Theta(z,t)=t^{-s/2}int e^{-|x-z|^2/2t}dnu(x); R(x)=int K(x-y)dnu(y) (regularized; defined up to a constant vector); 𝕀(nu)=∬x (tensor) K(x-y)e^{-|x|^2/2}dnu dnu, regularized as in D6, Section 4. c>0: |z|^{-s-1}=c int_0^oo tau^{-(s+3)/2}e^{-|z|^2/2tau}dtau.

**S1-A.** s>=2 an integer, V_1,...,V_M pairwise orthogonal s-planes through 0 in R^{Ms}, f:R^s->[0,1] measurable with compact support, p=E f(N)=1/M, int xf(x)e^{-|x|^2/2}dx=0, nu=(2pi)^{-s/2}sum_i f H^s|_{V_i}, rho(t)=E f(t^{1/2}N)/p, mu=e^{-|x|^2/2}nu. Then
tr 𝕀(nu)/c=-(1/p)int_0^oo tau^{-1/2}E[f(N)N.grad P_tau f(N)]dtau+(1-p)int_0^oo tau^{-1/2}E_mu[(|x|^2/tau)e^{-|x|^2/2tau}]rho(tau)dtau.
**S1-B.** If in S1-A rho<=1 and P_tf(z)+e^{-|z|^2/2t}(1-p rho(t))<=1 for all z in R^s, t>0, then Theta(z,t)<=1=Theta(0,1) for all z in R^{Ms}, t>0.
**S1-C.** Let s=k be an integer, V a k-plane in R^d, h(y)=dist(y,V), y' the projection of y to V, nu(B(x,r))<=Lambda r^k. Let G be a bounded C^1 domain in V whose closure meets supp nu only in dG, and suppose that the projection of R to V extends from G continuously to dG with a constant value there. If the right side converges absolutely, then
int_G int_V|x-y|^{-k-1}dnu(y)dx=int_G int_{R^d minus V}[k h(y)^2-|x-y'|^2](h(y)^2+|x-y'|^2)^{-(k+3)/2}dnu(y)dx.
**S1-D.** Let s=k>=2 be an integer and nu a reflectionless measure with nu(B(x,r))<=Lambda r^k for all balls, nu|_V=f H^k for a k-plane V, f>0 H^k-almost everywhere on V. Let P_h(x)=c_kh(h^2+|x|^2)^{-(k+1)/2} (probability density on V), chi>=0 smooth, radial, compactly supported on V, int chi=1, chi_r^z(x)=r^{-k}chi((x-z)/r). Then A=int_Vf chi_r^z dx+int_{R^d minus V}(P_{h(y)}*chi_r^z)(y')dnu(y) is finite and does not depend on r>0 and z in V; int h(y)|y-z|^{-k-1}dnu(y)<=C(k)Lambda for all z in V; and T^{-k}nu(z+T.) converges weakly to A H^k|_V for T->oo.
