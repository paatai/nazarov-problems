# Curated by Paata Ivanisvili
# Lemma 6: two clusters (main masses 1 and -0.7+0.4i at 0 and 1), each with a chain of tiny masses; fixed point iteration of Phi.
from mpmath import mp, mpc, mpf
mp.dps=120
p=[mpc(0),mpc(1)]; J=9
mu=[[mpc(1)],[mpc('-0.7','0.4')]]
for n in (0,1):
    for j in range(1,J+1): mu[n].append(mu[n][-1]*mpc('0.6','0.8')*mpf(10)**(-2)*mpf(4)**(-j))
e=[mu[1][0]/(p[0]-p[1]),mu[0][0]/(p[1]-p[0])]
d=[[None]+[mu[n][j-1]*mu[n][j]/(mu[n][0]*e[n]) for j in range(1,J+1)] for n in (0,1)]; D=[r[:] for r in d]
def pos(d): return [[p[n]+sum(d[n][1:j+1],mpc(0)) for j in range(J+1)] for n in (0,1)]
def ext(n,z,P): return sum(mu[1-n][i]/(z-P[1-n][i]) for i in range(J+1))
for it in range(40):
    P=pos(d); new=[r[:] for r in d]
    for n in (0,1):
        for j in range(J):
            A=sum(mu[n][i]*d[n][j+1]/(P[n][i]-P[n][j]) for i in range(j+1,J+1)); G=sum((mu[n][i]/(P[n][j]-P[n][i]) for i in range(j)),mpc(0))+ext(n,P[n][j],P); new[n][j+1]=A/G
    d=new
P=pos(d); al=[(mu[n][j],P[n][j]) for n in (0,1) for j in range(J+1)]
for n in (0,1):
    print('cluster',n,' max |d/D-1| =',mp.nstr(max(abs(d[n][j]/D[n][j]-1) for j in range(1,J+1)),5),
          ' relative residuals of the equations j=0..J-1:',mp.nstr(max(abs(sum(m/(P[n][j]-z) for m,z in al if z!=P[n][j]))/max(abs(m/(P[n][j]-z)) for m,z in al if z!=P[n][j]) for j in range(J)),5))
