// Curated by Paata Ivanisvili
// Random test (evidence only) of Theorem 4 for a full data file: F is programmed from the text of Section 6; all points are continuous, no vertices, no contact rule.
// ./rtest4 data.bin delta0 number seed
#include "cert4.h"
Cert c; double B,cc; double Wk(int k,double a,double b){ if(a>b)swap(a,b); if(a<=0)return c.Q*(1-c.p[k])-(b-a)/2; if(b>B){double K=B/b; return Wk(k,K*a,B)-(1-K)*(b-a)/2;}
 auto lin=[&](double s,int i){int j=min(c.cell(s),c.N1-1); double t=(s-c.x[j])/c.h[j]; return (1-t)*c.wc(k,i,j)+t*c.wc(k,i,j+1);}; // W_k(x_i,s)
 if(a>=cc){ double om=c.wc(k,c.mC,c.mC); if(b<=cc)return om; return om+(lin(b,c.mC)-om)*(b-a)/(b-cc); }
 int i=c.cell(a),j=min(c.cell(b),c.N1-1); double u=(a-c.x[i])/c.h[i],t=(b-c.x[j])/c.h[j]; if(i==j)return (1-u)*(1-t)*c.wc(k,j,j)+u*(1-t)*c.X(k,j)+(1-u)*t*c.wc(k,j,j+1)+u*t*c.wc(k,j+1,j+1); return (1-u)*lin(b,i)+u*lin(b,i+1); }
double F(double a,double b,double s){ double r=1e9; for(int k=0;k<c.L;k++)r=min(r,Wk(k,a,b)+c.p[k]*s); return r; }
int main(int ac,char**av){ c.load(av[1]); double d0=atof(av[2]); long NN=atol(av[3]); mt19937_64 G(atoi(av[4])); uniform_real_distribution<double> U(0,1); c.corners(); B=c.x[c.N1]; cc=c.x[c.mC]; const double Q=c.Q; double w[5]={9,9,9,9,9}; double at[5][6];
 auto rec=[&](int q,double v,double a,double b,double d,double s,double s2){ if(v<w[q]){w[q]=v; double z[6]={a,b,d,s,s2,0}; copy(z,z+6,at[q]);} };
 for(long it=0;it<NN;it++){ auto pt=[&](){double r=U(G); return r<.35?cc+(U(G)-.5)*.2*pow(U(G),2):r<.7?4.6*U(G):B*U(G);}; double b=pt(),a=U(G)<.4?b+(U(G)-.5)*.3*pow(U(G),2):pt(); if(a<=0||a>B||b<=0||b>B)continue; int md=it%4; double d=md==0?3*(2*U(G)-1):md==1?.3*(2*U(G)-1):md==2?.02*(2*U(G)-1):(2*U(G)-1)*(1+a);
  double ap=a+d,am=a-d; int k=c.L*U(G); rec(0,Wk(k,a,b)-.5*Wk(k,ap,b)-.5*Wk(k,am,b),a,b,d,k,0); // concavity of W_k
  double sm=U(G)<.4?1:U(G)<.3?Q:1+(Q-1)*U(G),gp=Wk(0,ap,b); if(gp>0)rec(1,Wk(0,a,b)-.5*(2*Q-sm)/Q*gp-.5*F(am,b,sm),a,b,d,sm,gp); // jump: w_-=sm, w_+=2Q-sm
  double w1=1+(Q-1)*U(G),w2=1+(Q-1)*U(G),m2=1+(w2-1)*U(G); rec(2,F(a,b,(w1+w2)/2)-.5*F(ap,b,w1)-.5*m2*F(am,b,w2/m2),a,b,d,w1,w2); // general splitting with m_1=1
  double w3=min(2*Q-1,Q+(Q-1)*U(G)),w4=2*(Q-(Q-1)*.3*U(G))-w3; if(w4>=1&&w4<=Q){ double m3=w3/Q*(1+(Q-1)*U(G)*.2); m3=min(m3,w3); rec(3,F(a,b,(w3+w4)/2)-.5*m3*F(ap,b,w3/m3)-.5*F(am,b,w4),a,b,d,w3,w4); }
  double e=min(a,b)>0?-fabs(a-b)/2:1-fabs(a-b)/2; rec(4,F(a,b,1)+d0-e,a,b,0,1,0); }
 const char*nm[5]={"concavity of W_k","jump (K6)","splitting, w_i<=Q","splitting, w_1>Q","obstacle"}; for(int q=0;q<5;q++)printf("%-20s min slack %.3e at a=%.5f b=%.5f d=%.5f (%.4g, %.4g)\n",nm[q],w[q],at[q][0],at[q][1],at[q][2],at[q][3],at[q][4]); }
