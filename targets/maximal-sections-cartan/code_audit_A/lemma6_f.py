# Curated by Paata Ivanisvili
# signed P_k'(0) in dimension 3m+2 (floating point) from the recursion of the Legendre polynomials
def lamf(m,k):
    d=3*m+2; P=[1.0,0.0]; Q=[0.0,1.0]
    for q in range(1,k): P.append(-q*P[q-1]/(q+d-2)); Q.append(((2*q+d-2)*P[q]-q*Q[q-1])/(q+d-2))
    return Q[k]
