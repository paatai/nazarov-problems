Curated by Paata Ivanisvili

# Statement for a blind reconstruction (constructor D, part 7)
Setting: K(z)=z|z|^{-s-1} on R^d, s>=3 an integer. For a measure nu>=0 on R^d with nu(B(x,R))<=Lambda R^s let Theta(z,t)=t^{-s/2}int exp(-|x-z|^2/2t)dnu(x). For functions r, W: R->[0,oo) put
D(z,t)=int_R r(l)Theta(z,te^l)dl, X_{W,t}(x)=x int_R W(l)(te^l)^{-(s+1)/2}exp(-|x|^2/(2te^l))dl, I(nu;X)=(1/2)∬K(x-y).(X(x)-X(y))dnu(x)dnu(y).

**Theorem N.** Let r and W be bounded, integrable, not identically 0, continuous up to finitely many jumps, W(l)->0 for l->oo, W(l)<=C e^{delta l} for l<=0 with some delta>1/2. There is s_0=s_0(r,W) such that for all integers s>=s_0 and all d>=3s there is a finite measure nu on R^d with growth s such that the supremum of D over R^d x (0,oo) is attained, all its maximum points have the form (0,t*), and I(nu;X_{W,t*})<0 for each of them.

**Lemma P.** Let nu be as above in R^n, n-s>1, U(z,y)=(1-s)^{-1}int[(y^2+|z-x|^2)^{(1-s)/2}-(1+|x|^2)^{(1-s)/2}]dnu(x) (assume convergence), T=d_yU, G=grad_zU, Lf=Delta_zf+f_yy+((s-n)/y)f_y in y>0. If c>=n/(n-s-1), then L(T^2+c|G|^2)>=0.
