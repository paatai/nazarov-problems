\\ Curated by Paata Ivanisvili
\\ Independent exact check (PARI/GP) of the polynomial identity in Lemma B.4, of the certificate for q_0, and of the counterexample d=20, s=11.
W = prod(k=1,4,(x+k+I*h))*prod(k=0,4,(x+19/4+k-I*h));
RE = 4^5*real(W);
C = 1024*x^9+44800*x^8+(4096*u+842880)*x^7+(158720*u+8920800)*x^6+(6144*u^2+2385280*u+58292052)*x^5\
 +(207360*u^2+17842400*u+242630115)*x^4+(4096*u^3+2241920*u^2+69644888*u+639031370)*x^3\
 +(117760*u^3+9332000*u^2+131403870*u+1017815225)*x^2+(1024*u^4+699520*u^3+11746052*u^2+82656530*u+878489574)*x\
 +24320*u^4+410400*u^3-2175405*u^2-24507625*u+307245960;
print("Re W identity: ", RE - subst(C,u,h^2) == 0);
q0 = 24320*u^4+410400*u^3-2175405*u^2-24507625*u+307245960;
print("certificate:   ", q0 - 5*(4864*(u^2+(135/16)*u-85)^2+45524*u^2+2075275*u+26306792) == 0);
print("Sturm count of roots of q0 in [0,10^9]: ", polsturm(q0,[0,10^9]));
print("product for d=20,s=11,l=0,eta=3: ", prod(k=0,4,(k+3*I)*(5+k-3*I)));
\\ half-integers l/2: direct test of sup Theta < Pi for d<=19 on a grid (illustration only)
th(b,e)=if(b==0,-Pi/2+imag(lngamma(1+I*e)),imag(lngamma(b+I*e)));
Th(x,s,t,e)=th(x+s,e)+th(x+t,e)-th(x,e)-th(x+s+t,e);
M=0;for(l=0,6,for(j=1,200,M=max(M,Th(l/2,19/4,19/4,j/20))));print("max Theta, d=19, s=10.5, grid: ",M);
M=0;for(l=0,6,for(j=1,200,M=max(M,Th(l/2,5,5,j/20))));print("max Theta, d=20, s=11, grid: ",M,"  minus Pi: ",M-Pi);
