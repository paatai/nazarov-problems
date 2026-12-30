// Curated by Paata Ivanisvili
// Common definitions: graded tensor grid, slopes, arrays W[k][i][j] (symmetric in i,j).
#pragma once
#include <bits/stdc++.h>
using namespace std; typedef vector<double> V;
const int OUT=22; struct Cert{ int N,n,L,N1,mC; double Q; vector<double> om; // x[mC]=c corner: W_k=-p_k there; for c<=a<=b: W_k(a,b)=-p_k+(W_k(c,b)+p_k)(b-a)/(b-c)
  // lines 0..N1 carry the inequalities (x[N1]=B1); nodes N1+1..N (up to 2*B1) are only targets of splittings
 V x,h,p; vector<V> W; // x[0..N], h[i]=x[i+1]-x[i], p[0..L-1]
 double& w(int k,int i,int j){return W[k][i*n+j];} double wc(int k,int i,int j)const{return W[k][i*n+j];}
 double ph(int k,int i,int j)const{return W[k][i*n+j]+p[k]*Q;}
 int lev(double q)const{ if(q<=0)return 0; int k=upper_bound(p.begin(),p.end(),q)-p.begin()-1; return min(k,L-2);} // p[k]<=q<p[k+1]
 int need(double G)const{ return lower_bound(p.begin(),p.end(),G/Q)-p.begin(); }                                     // smallest k with p[k]*Q>=G
 double Phi(int i,int j,double q)const{ if(q<=0)return wc(0,i,j); int k=lev(q); double t=(q-p[k])/(p[k+1]-p[k]); return (1-t)*ph(k,i,j)+t*ph(k+1,i,j);}
 double slope(int i,int j,int k)const{return (ph(k+1,i,j)-ph(k,i,j))/(p[k+1]-p[k]);}
 int cell(double a)const{ int m=upper_bound(x.begin(),x.end(),a)-x.begin()-1; return max(0,min(m,N-1)); }
 V XT; // XT[k*N+j]: corner value (x_{j+1},x_j) of the left branch in the diagonal cell j; Phi-values convex in p
 double X(int k,int j)const{return XT[k*N+j];}
 double B1()const{return x[N1];}
 // R=W+|x| on the line b=B1 is rho_k(t), concave and nonincreasing; outside the box R(a,b)=rho_k(a*B1/b)
 double rho(int k,double t)const{int m=min(cell(t),N1-1); double u=(t-x[m])/h[m]; return (1-u)*(wc(k,m,N1)+(x[N1]-x[m])/2)+u*(wc(k,m+1,N1)+(x[N1]-x[m+1])/2);}
 double drho(int k,double t,int side)const{int m=min(cell(t),N1-1); if(side<0&&t<=x[m]+1e-12&&m>0)m--; if(side>0&&m<N1-1&&t>=x[m+1]-1e-12)m++; return (wc(k,m+1,N1)-wc(k,m,N1))/h[m]-.5;}
 // R(a,b)=rho(a*B1/b) on the edge a=const, y0<=b<=y1: concave in b; upper bound of its excess over the chord (kinks exactly, plus curvature between kinks)
 double edgeDev(int k,double a,double y0,double y1)const{ double B=x[N1],t0=a*B/y0,t1=a*B/y1,R0=rho(k,t0),R1=rho(k,t1),e=0,cur=0; double bp=y0; int m=min(cell(t0),N1-1); if(x[m]>=t0-1e-13)m--; 
   for(;;m--){ double bn=(m>=0&&x[m]>t1+1e-13)?a*B/x[m]:y1; double sl=fabs((wc(k,m+1,N1)-wc(k,m,N1))/h[m]-.5); cur=max(cur,(bn-bp)*(bn-bp)/4*sl*a*B/(bp*bp*bp)); if(bn==y1)break; e=max(e,rho(k,x[m])-(R0+(R1-R0)*(bn-y0)/(y1-y0))); bp=bn; } return e+cur; }
 // first outer strip: no reserve on b=B1, so the excess is bounded by beta*(value), beta=(b-B1)/(y1-B1)
 double errfirst(int k,int i)const{ double B=x[N1],y1=x[N1+1],D=y1-B,e=0; for(int q=i;q<=i+1;q++){ double a=x[q]; if(a==0)continue; double r0=-drho(k,a,-1)*a/B,ch=(rho(k,a*B/y1)-rho(k,a))/D; e=max(e,D*max(0.,r0-ch)); }
   double s=0; for(int m=i;m>=1&&x[m]>x[i]*B/y1-1e-12;m--)s+=x[m]*max(0.,drho(k,x[m],-1)-drho(k,x[m],1)); return e+s*D/B; }
 void setOuter(){ for(int k=0;k<L;k++)for(int l=N1+1;l<=N;l++)for(int i=1;i<=N1;i++){ double y=rho(k,x[i]*x[N1]/x[l])-(x[l]-x[i])/2; w(k,i,l)=w(k,l,i)=y; } }
 double errcell(int k,int i,int l)const{ double b=x[N1],y0=x[l],y1=x[l+1],e=0; for(int q=i;q<=i+1;q++)if(x[q]>0)e=max(e,edgeDev(k,x[q],y0,y1));
   return e+h[i]*b/(4*y0)*max(0.,drho(k,x[i]*b/y1,1)-drho(k,x[i+1]*b/y0,-1)); }
 void corners(){ XT.assign(L*N,0.); vector<int> st(L); V y(L); for(int j=0;j<mC;j++){ for(int k=0;k<L;k++){ double s=j>0?(wc(k,j,j)-wc(k,j-1,j))/h[j-1]:0.5; double X1=wc(k,j,j)+h[j]*s;
    double X2=j+2<=N1?wc(k,j+1,j+1)-h[j]*(wc(k,j+1,j+2)-wc(k,j+1,j+1))/h[j+1]:2*wc(k,N1,N1)-wc(k,N1-1,N1); double O=wc(k,j,j+1); y[k]=max(O,min(min(X1,X2),wc(k,j,j)+wc(k,j+1,j+1)-O))+O+2*p[k]*Q; }
   int m=0; for(int k=0;k<L;k++){ while(m>=2){int a=st[m-2],b=st[m-1]; if((y[b]-y[a])*(p[k]-p[a])>=(y[k]-y[a])*(p[b]-p[a]))m--; else break;} st[m++]=k; }
   for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1]; for(int k=a+1;k<b;k++)y[k]=y[a]+(y[b]-y[a])*(p[k]-p[a])/(p[b]-p[a]);} for(int k=0;k<L;k++)XT[k*N+j]=y[k]-wc(k,j,j+1)-2*p[k]*Q; } }
 double interp(int k,double a,int j)const{int m=cell(a); double t=(a-x[m])/h[m]; return (1-t)*wc(k,m,j)+t*wc(k,m+1,j);}
 // g at the point (a, x_j+t*h_j), also beyond the diagonal
 double gAt(double a,int j,double t)const{ int m=cell(a); double u=(a-x[m])/h[m]; if(m!=j)return (1-u)*(1-t)*wc(0,m,j)+u*(1-t)*wc(0,m+1,j)+(1-u)*t*wc(0,m,j+1)+u*t*wc(0,m+1,j+1); double al=min(u,t),be=max(u,t); return (1-al)*(1-be)*wc(0,j,j)+al*(1-be)*X(0,j)+(1-al)*be*wc(0,j,j+1)+al*be*wc(0,j+1,j+1); }
 double mixed(int m,int j)const{ // g_ab of cell m x j (left branch in the diagonal cell)
   if(m==j)return (wc(0,j,j)+wc(0,j+1,j+1)-wc(0,j,j+1)-X(0,j))/(h[j]*h[j]); return (wc(0,m,j)+wc(0,m+1,j+1)-wc(0,m+1,j)-wc(0,m,j+1))/(h[m]*h[j]);}
 void levels(double pmin,double ratio,double dpm){ p={0}; for(double y=pmin;y<1-.5*dpm;y+=min(dpm,y*(ratio-1)))p.push_back(round(y*1073741824)/1073741824); p.push_back(1); L=p.size(); }
 void grid(vector<pair<double,double>> seg,double cor){ x={0}; double c=0; for(auto&s:seg){ while(c<s.first-1e-9){c+=s.second; x.push_back(c);} } N1=x.size()-1; mC=-1; for(int i=0;i<=N1;i++)if(fabs(x[i]-cor)<1e-9)mC=i; if(mC<0){puts("corner is not a grid point");exit(1);} double b=x[N1]; { double st=1/8.,y=b; while(y+1.5*st<2*b){ y+=st; x.push_back(y); st=ceil(st*1.06*64)/64; } x.push_back(2*b); } N=x.size()-1;n=N+1;h.resize(N);for(int i=0;i<N;i++)h[i]=x[i+1]-x[i]; }
 void slave(int k){ for(int j=mC+1;j<=N1;j++){ double q=(wc(k,mC,j)-om[k])/(x[j]-x[mC]); for(int i=mC+1;i<=j;i++)w(k,i,j)=w(k,j,i)=om[k]+q*(x[j]-x[i]); } w(k,mC,mC)=om[k]; }
 double ax(int i,int j)const{return fabs(x[i]-x[j])/2;}
 void save(const char*f)const{FILE*o=fopen(f,"wb");fwrite(&N,4,1,o);fwrite(&L,4,1,o);fwrite(&N1,4,1,o);fwrite(&Q,8,1,o);fwrite(x.data(),8,n,o);fwrite(p.data(),8,L,o);for(auto&a:W)fwrite(a.data(),8,n*n,o);fwrite(&mC,4,1,o);fclose(o);}
 bool load(const char*f){FILE*o=fopen(f,"rb"); if(!o)return false; size_t r=fread(&N,4,1,o)+fread(&L,4,1,o)+fread(&N1,4,1,o)+fread(&Q,8,1,o);n=N+1;x.resize(n);p.resize(L);r+=fread(x.data(),8,n,o)+fread(p.data(),8,L,o);W.assign(L,V(n*n));for(auto&a:W)r+=fread(a.data(),8,n*n,o);r+=fread(&mC,4,1,o);fclose(o);h.resize(N);for(int i=0;i<N;i++)h[i]=x[i+1]-x[i];return true;}
};
// One strip x_j<=b<=x_{j+1}: vertices v=0..N+1 on the a-axis: grid points 0..j, the diagonal a=b, grid points j+1..N.
struct Strip{ const Cert&c; int j; vector<int> i0,i1; vector<char> dg; vector<int> kc; const vector<int>&kp; // kc[m]: contact level of the cell m x j
 Strip(const Cert&c_,int j_,const vector<int>&kap):c(c_),j(j_),kp(kap){ int n=c.n; for(int m=0;m<=j;m++){i0.push_back(m);i1.push_back(m);dg.push_back(0);} i0.push_back(j);i1.push_back(j+1);dg.push_back(1); for(int m=j+1;m<=c.N;m++){i0.push_back(m);i1.push_back(m);dg.push_back(0);}
  kc.resize(c.N); for(int m=0;m<c.N;m++){ int r; if(m!=j)r=min(min(kap[m*n+j],kap[(m+1)*n+j]),min(kap[m*n+j+1],kap[(m+1)*n+j+1])); else {r=min(kap[j*n+j],min(kap[j*n+j+1],kap[(j+1)*n+j+1])); if(j>0)r=min(r,kap[(j-1)*n+j]); if(j+2<=c.N)r=min(r,kap[(j+1)*n+j+2]);} kc[m]=r;} }
 // slack on the two grid lines and the defect E for the pair (vp,vm)
 void margins(int vp,int vm,double MJ,double&m0,double&m1)const{ const double Q=c.Q; double G0=c.wc(0,i0[vp],j),G1=c.wc(0,i1[vp],j+1); m0=(G0>0&&c.slope(i0[vm],j,c.lev(G0/Q+1e-9))>1e-7)?MJ:0; m1=(G1>0&&c.slope(i1[vm],j+1,c.lev(G1/Q+1e-9))>1e-7)?MJ:0; if(j==0)m0=0; }
 // mode 0: need R0,R1>=0 and R0+R1>=E; mode 1 (2): g(z+) is positive only on line j (j+1): need R0>=E (R1>=E); mode 3: g(z+)<=0, nothing needed.
 int eval(int vp,int vm,double cbar,double&R0,double&R1,double&E,double&a0,double&a1)const{ const double Q=c.Q; a0=(c.x[i0[vp]]+c.x[i0[vm]])/2; a1=(c.x[i1[vp]]+c.x[i1[vm]])/2; R0=R1=E=0;
  double G0=c.wc(0,i0[vp],j),G1=c.wc(0,i1[vp],j+1),q0=G0/Q,q1=G1/Q; if(G0<=0&&G1<=0)return 3;
  R0=c.interp(0,a0,j)-.5*G0-.5*c.Phi(i0[vm],j,q0); R1=c.interp(0,a1,j+1)-.5*G1-.5*c.Phi(i1[vm],j+1,q1);
  double gm=0; if(dg[vp]!=dg[vm])for(int m=c.cell(a0);m<=c.cell(a1-1e-12);m++)gm=max(gm,c.mixed(m,j));
  if(G0<=0||G1<=0){ bool f=G0>0; double len=f?G0/(G0-G1):G1/(G1-G0),q=f?q0:q1; int ip=f?i0[vm]:i1[vm],jp=f?j:j+1,io=f?i1[vm]:i0[vm],jo=f?j+1:j; const double TQ=2e-5; double So=c.slope(io,jo,c.lev(q+TQ)),Sp=(c.Phi(ip,jp,q)-c.wc(0,ip,jp))/q;
   // zero of g(z+): at t=ts the slack is evaluated directly (Rs), with the linear upper bound for g(z-)
   double ts=f?len:1-len; if(dg[vp]){ double k0=min(0.,cc(0)); for(int it=0;it<60;it++){ double F=(1-ts)*G0+ts*G1+ts*(1-ts)*k0,dF=G1-G0+(1-2*ts)*k0; ts-=F/dF; } ts=min(1.,max(0.,ts)); }
   double b=c.x[j]+ts*c.h[j],ap=dg[vp]?b:c.x[i0[vp]],am=dg[vm]?b:c.x[i0[vm]]; double Rs=c.gAt((ap+am)/2,j,ts)-.5*((1-ts)*c.wc(0,i0[vm],j)+ts*c.wc(0,i1[vm],j+1));
   double L2=f?ts:1-ts; E=.5*L2*q*max(0.,So-Sp)+.5*c.h[j]*c.h[j]*gm*L2*L2; if(dg[vm])E+=.5*cbar; if(dg[vp]&&cc(0)>0)E+=1; double Rm=max(0.,Rs); if(Rs<-1e-14&&dg[vm])E+=1; E-=min(E,Rm); return f?1:2; }
  const double TQ=2e-5; double Sa,Sb; if(q1>=q0){Sa=c.slope(i0[vm],j,c.lev(q1+TQ)); Sb=c.slope(i1[vm],j+1,c.lev(q0-TQ));} else {Sa=c.slope(i1[vm],j+1,c.lev(q0+TQ)); Sb=c.slope(i0[vm],j,c.lev(q1-TQ));} // TQ: q may cross a slope level when the data are finally shifted
  E=.5*fabs(q1-q0)*max(0.,Sa-Sb)+.5*c.h[j]*c.h[j]*gm;
  if(dg[vp]){double cc=c.X(0,j)+c.wc(0,j,j+1)-c.wc(0,j,j)-c.wc(0,j+1,j+1); E+=.5*max(0.,cc)*(2-1/Q); if(dg[vm])E+=max(0.,-cc);} if(dg[vm])E+=.5*cbar; return 0; }
 double cc(int k)const{return c.X(k,j)+c.wc(k,j,j+1)-c.wc(k,j,j)-c.wc(k,j+1,j+1);} // correction t(1-t)cc on the diagonal
 double ccm()const{double r=0; for(int k=0;k<c.L;k++)r=max(r,cc(k)); return r;}
 bool autoVertex(int vp,int vm)const{ double G=max(c.wc(0,i0[vp],j),c.wc(0,i1[vp],j+1)); if(dg[vp])G+=.25*max(0.,cc(0)); if(G<=0)return true; int kq=min(c.need(G+1e-9),c.L-1); double a0=(c.x[i0[vp]]+c.x[i0[vm]])/2,a1=(c.x[i1[vp]]+c.x[i1[vm]])/2; int m1=c.cell(a0),m2=c.cell(a1);
   if(!dg[vp]&&!dg[vm]&&a0==c.x[m1])return kp[m1*c.n+j]>=kq&&kp[m1*c.n+j+1]>=kq; if(a1==c.x[m2]&&m2>m1)m2--; for(int m=m1;m<=m2;m++)if(kc[m]<kq)return false; return true; }
 double Gmax(int vp)const{double g=max(max(c.wc(0,i0[vp],j),c.wc(0,i1[vp],j+1)),max(c.wc(0,i0[vp+1],j),c.wc(0,i1[vp+1],j+1))); if(dg[vp]||dg[vp+1]){double cc=c.X(0,j)+c.wc(0,j,j+1)-c.wc(0,j,j)-c.wc(0,j+1,j+1); g+=.25*max(0.,cc);} return g;}
 bool autoBox(int vp,int vm,double G)const{ double lo=(c.x[i0[vp]]+c.x[i0[vm]])/2,hi=(c.x[i1[vp+1]]+c.x[i1[vm+1]])/2; int kq=min(c.need(G),c.L-1); int m1=c.cell(lo),m2=c.cell(hi-1e-12); for(int m=m1;m<=m2;m++)if(kc[m]<kq)return false; return true; }
};
