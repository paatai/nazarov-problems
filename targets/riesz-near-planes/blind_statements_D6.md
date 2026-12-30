Curated by Paata Ivanisvili

# Statements for a blind reconstruction (constructor D, part 6)
Setting: K(z)=z|z|^{-s-1} on R^d. nu, mu are non-negative measures.

**Theorem A.** For real s>0, three different points 0,x,y of R^d, w=u+iv, N_w=|ux-y|^2/v+v|x|^2, A^2=|x|^2|y|^2-(x.y)^2, 𝒟={0<u<1,|w-1/2|>1/2} (ideal triangle in the hyperbolic plane {v>0}, dA=du dv/v^2):
K(x).K(x-y)+K(y).K(y-x)+K(x).K(y)=(1/(2s c_s))int_𝒟[4s(s+1)A^2N_w^{-s-2}-s(s-1)N_w^{-s}]dA(w), c_s=int_0^oo(t+1/t)^{-s-1}dt/t.

For Theorems B and C let 1<s<d, nu(B(x,r))<=Lambda r^s for all balls, Theta(z,t)=t^{-s/2}int exp(-|x-z|^2/2t)dnu(x). nu is *reflectionless* if (1/2)∬K(x-y).(psi(x)-psi(y))dnu dnu=0 for all Lipschitz vector fields psi with compact support and int psi dnu=0.

**Lemma B1.** If Theta(z,t)<=Theta(0,1) for all z in R^d, t>0, and C is the covariance matrix of the probability measure proportional to exp(-|x|^2/2)dnu, then this measure has mean 0, 0<=C<=1, tr C=s.

**Theorem B.** Let nu != 0 be reflectionless, nu(rho A)=rho^s nu(A) for all rho>0, Theta(z,1)<=Theta(0,1) for all z. Then s is an integer and nu=c H^s restricted to a linear space of dimension s.

**Theorem C.** Suppose for some (s,d): (M*) whenever nu != 0 has growth s, Theta(z,t)<=Theta(0,1) for all z,t, and nu is not a multiple of H^s on an s-plane, then the matrix ∬x (tensor) K(x-y)e^{-|x|^2/2}dnu(x)dnu(y) (suitably regularized) is not 0. Then: (a) if s is not an integer, every reflectionless nu of growth s is 0, and a finite measure mu without atoms with bounded s-Riesz transform on L^2(mu) vanishes on sets of finite H^s-measure; (b) if s=n is an integer, a finite measure mu without atoms with bounded n-Riesz transform on L^2(mu) is n-rectifiable on the set of positive upper n-density. [For (b) one may use: it is enough that at mu-almost every such point one non-zero tangent measure has comparable ball masses on its support.]

**Theorem D.** (Setting: laws P of zero fields with (I1), (I2), see Section 6 of the main text.) If almost every measure of P with a light place has a set of positive measure of points z with int_0^1theta(z,t)^2dt/t<oo, then P is dissipative, or P conditioned on int_0^1theta(0,r)^2dr/r=oo is a conservative law without light places.
