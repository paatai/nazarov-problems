# Curated by Paata Ivanisvili.  Numerical check (evidence only) of the one-scale pattern of blind_reconstruction_S.md.
# Pattern: A=(1+chi)p, B=(1-chi)conj(q), chi=sgn(sin w); a=H0 A, b=H0 B, c=-H0(b A), H0 = sgn(D).
import numpy as np
M=2048; s=2; gam=1/(2*s+3)
w=2*np.pi*(np.arange(M)+0.5)/M
z=np.exp(1j*w); chi=np.sign(np.sin(w))
p=z*(1-z**2)**s*(z**2-gam); q=z**2*(1-z**2)**s
A=(1+chi)*p; B=(1-chi)*np.conj(q)
fr=np.fft.fftfreq(M,1/M)
def coef(u): return np.fft.fft(u)/M*np.exp(-1j*fr*w[0])
def synth(c): return np.fft.ifft(c*M*np.exp(1j*fr*w[0]))
def H0(u):
    c=coef(u); sg=np.sign(fr); sg[M//2]=0; return synth(c*sg)
a=H0(A); b=H0(B); c=-H0(b*A)
print("means A,B,bA,ab:",[abs(np.mean(v)) for v in (A,B,b*A,a*b)])
print("max|A*B|:",np.max(abs(A*B)))
print("(P1) max|H0c+bH0a|:",np.max(abs(H0(c)+b*H0(a))))
print("(P2) max|H0c+H0(ab)-aH0b|:",np.max(abs(H0(c)+H0(a*b)-a*H0(b))))
ac=coef(a); bc=coef(b)
idx=lambda k:int(k)%M
print("a_k b_-k, k=1..8 :",np.round([ac[idx(k)]*bc[idx(-k)] for k in range(1,9)],6))
print("a_-k b_k, k=1..8 :",np.round([ac[idx(-k)]*bc[idx(k)] for k in range(1,9)],12))
# the matrix of T=[H0,c]+b[H0,a]: kernel S(x',x)k(x',x), S=-i cot((x-x')/2) (alternating-point quadrature on the grid)
sg=np.sign(fr); sg[M//2]=0
F=np.exp(1j*np.outer(w,fr))/np.sqrt(M)
Hm=(F*sg)@F.conj().T
T=Hm*c[None,:]-c[:,None]*Hm+b[:,None]*(Hm*a[None,:]-a[:,None]*Hm)
one=np.ones(M)
print("||T||:",np.linalg.norm(T,2)," rms(T1):",np.linalg.norm(T@one)/np.sqrt(M)," rms(T^t 1):",np.linalg.norm(T.T@one)/np.sqrt(M))
for R in range(-9,10):
    e=np.exp(1j*R*w); print(R,np.round(np.vdot(e,T@e)/M,6))
