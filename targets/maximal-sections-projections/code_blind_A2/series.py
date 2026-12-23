# Curated by Paata Ivanisvili
# Claim 4: formal solution g = a ln S + sum_{j>=1} c_j S^{2j} of Var g(St) = 1/(1-S^2), a > 0; are all c_j >= 0?  w = t^2 ~ Beta(1/2, b), b = (d-2)/2.
import mpmath as mp
mp.mp.dps=60
def coeffs(d,J):
    A=mp.mpf(1)/2; B=mp.mpf(d-2)/2; E=[mp.mpf(1)]
    for j in range(1,2*J+1): E.append(E[-1]*(A+j-1)/(A+B+j-1))                         # E t^{2j}
    psi=lambda s: (mp.digamma(A+s)-mp.digamma(A+B+s))/2                                 # E[t^{2s} ln t]/E t^{2s}
    a=1/mp.sqrt((mp.polygamma(1,A)-mp.polygamma(1,A+B))/4); c=[mp.mpf(0)]
    for j in range(1,J+1):
        cov=E[j]*(psi(j)-psi(0)); s=1-mp.fsum(c[i]*c[j-i]*(E[j]-E[i]*E[j-i]) for i in range(1,j)); c.append(s/(2*a*cov))
    return a,c
if __name__=="__main__":
    for d in (3,4,5,6,7,8,9,10,12,15,20,30,60,200):
        a,c=coeffs(d,120); neg=[j for j in range(1,121) if c[j]<0]
        print("d=%3d a=%.4f c_1..c_6 = %s  negative j: %s"%(d,a," ".join(mp.nstr(x,4) for x in c[1:7]),(neg[:6],len(neg)) if neg else "none up to 120"))
