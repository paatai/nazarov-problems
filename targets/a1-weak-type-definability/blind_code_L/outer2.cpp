// Curated by Paata Ivanisvili
// Lower bounds for the outer function h (N027, definability) on lattices; every operation is a chord or a jump.
// Jump z -> z+, z-: 2h(z) >= h(z+)+h_q(z-), q = product of the coordinates of z+.
// Levels k < KF, q >= qmin 4^-k: h_q from below by the biconcave hull for a node q_l of a geometric q-grid; every value is alpha+beta q for an
// explicit strategy, so alpha+beta q <= h_q for all q. Otherwise: hull of h(u,.) and the value q(1-u) at v = 0 on the line u.
// Levels k = 1..K-1: the square [0,2^-k]^2 with N x N cells, started from the concave interpolation of level k-1.
// Optional start from a file with N/2 x N/2 cells per level (values are interpolated; still lower bounds).
// Usage: outer2 N iterations outfile K qmin nodesPerOctave KF [startfile]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V; int N; double s0=1;
inline double& A(V&h,int i,int j){return h[(size_t)i*(N+1)+j];} static vector<int> st;
double hullrow(V&h,int i){ st.clear(); double ch=0; double*r=&A(h,i,0); for(int j=0;j<=N;j++){ while(st.size()>=2){int p=st[st.size()-2],q=st.back(); if((r[q]-r[p])*(j-p)<=(r[j]-r[p])*(q-p))st.pop_back(); else break;} st.push_back(j);}
  for(size_t s=0;s+1<st.size();s++){int p=st[s],q=st[s+1]; for(int j=p+1;j<q;j++){double v=r[p]+(r[q]-r[p])*(j-p)/(q-p); if(v>r[j]){ch=max(ch,v-r[j]); r[j]=v; A(h,j,i)=v;}}} return ch;}
// hull of X = value at q_l, B = beta (derivative in q) carried along
double hullrow2(V&X,V&B,int i,double tol){ st.clear(); double ch=0; double*r=&A(X,i,0),*b=&A(B,i,0); for(int j=0;j<=N;j++){ while(st.size()>=2){int p=st[st.size()-2],q=st.back(); if((r[q]-r[p])*(j-p)<=(r[j]-r[p])*(q-p))st.pop_back(); else break;} st.push_back(j);}
  for(size_t s=0;s+1<st.size();s++){int p=st[s],q=st[s+1]; for(int j=p+1;j<q;j++){double l=double(j-p)/(q-p),v=r[p]+(r[q]-r[p])*l; if(v>r[j]+tol){ch=max(ch,v-r[j]); r[j]=v; A(X,j,i)=v; b[j]=b[p]+(b[q]-b[p])*l; A(B,j,i)=b[j];}}} return ch;}
void jumprow(V&h,V&f,int i,double qmax){ double u=s0*i/N; double*r=&A(h,i,0); double*w=&A(f,i,0); int tp=1;
  for(int jp=1;jp<=N;jp++){ double q=u*(s0*jp/N), b=q*(1-u); if(q>=qmax)break; while(tp<N && (r[tp+1]-b)*tp>=(r[tp]-b)*(tp+1)) tp++; double sl=(r[tp]-b)/tp;
    for(int jm=jp&1;jm<=N;jm+=2){ double x= jm<tp? b+sl*jm : r[jm]; double val=.5*(r[jp]+x); int j=(jp+jm)/2; if(val>w[j])w[j]=val; if(jm>tp&&jm>jp)break; } } }
int main(int c,char**v){ N=atoi(v[1]); int T=atoi(v[2]),K=atoi(v[4]); double qmin=atof(v[5]); int npo=atoi(v[6]),KF=c>7?atoi(v[7]):1; V h((size_t)(N+1)*(N+1),0.0); FILE*o=fopen(v[3],"wb"); FILE*si=c>8?fopen(v[8],"rb"):0; int N2=N/2; V g2((size_t)(N2+1)*(N2+1));
 for(int k=0;k<K;k++){ int it; double d=0; if(si){ if(fread(g2.data(),8,g2.size(),si)!=g2.size())return 1; for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){int a=i/2,b=(i+1)/2,p=j/2,q=(j+1)/2; auto B=[&](int x,int y){return g2[(size_t)x*(N2+1)+y];}; double t=.25*(B(a,p)+B(a,q)+B(b,p)+B(b,q)); if(t>A(h,i,j))A(h,i,j)=t;}
    for(int l=0;l<60;l++){double c2=0; for(int i=0;i<=N;i++)c2=max(c2,hullrow(h,i)); for(int i=N;i>=0;i--)c2=max(c2,hullrow(h,i)); if(c2<1e-15*s0)break;} }
  for(it=0;it<T;it++){ V f=h; for(int i=1;i<=(k?N:N-1);i++)jumprow(h,f,i,k<KF?qmin*s0*s0:9.);
    if(k<KF&&qmin<1){ double qs=s0*s0; double ra=pow(2.,1./npo); int L=(int)ceil(-log2(qmin)*npo)+1; for(int l=0;l<=L;l++){ double ql=qs*pow(ra,-(double)l); V X=h,B(h.size(),0.0);
        for(int i=0;i<=N;i++){double be=1-s0*i/N; A(X,i,0)=ql*be;A(X,0,i)=ql*be;A(B,i,0)=be;A(B,0,i)=be;}
        for(int z=0;z<100;z++){double cc=0; for(int i=0;i<=N;i++)cc=max(cc,hullrow2(X,B,i,1e-15*qs)); for(int i=N;i>=0;i--)cc=max(cc,hullrow2(X,B,i,1e-15*qs)); if(cc<1e-10*qs)break;}
        double qa=l==L?0:ql/sqrt(ra),qb=l==0?2*qs:ql*sqrt(ra);
        for(int i=1;i<=(k?N:N-1);i++){ double u=s0*i/N; int j0=max(1,(int)(qa/u*N/s0)-1),j1=min(N,(int)(qb/u*N/s0)+1); for(int jp=j0;jp<=j1;jp++){double q=u*(s0*jp/N); if(q<qmin*qs||q<qa||q>=qb)continue; double*x=&A(X,i,0),*b=&A(B,i,0),*w=&A(f,i,0); double hp=A(h,i,jp),dq=q-ql;
            for(int jm=jp&1;jm<=N;jm+=2){double val=.5*(hp+x[jm]+b[jm]*dq); int j=(jp+jm)/2; if(val>w[j])w[j]=val;} } } } }
    for(int i=0;i<=N;i++)for(int j=0;j<i;j++){double m=max(A(f,i,j),A(f,j,i));A(f,i,j)=A(f,j,i)=m;}
    for(int l=0;l<60;l++){double c2=0; for(int i=0;i<=N;i++)c2=max(c2,hullrow(f,i)); for(int i=N;i>=0;i--)c2=max(c2,hullrow(f,i)); if(c2<1e-15*s0)break;}
    d=0; for(size_t s=0;s<f.size();s++)d=max(d,f[s]-h[s]); h=f; printf("  level %d it %d change %.1e\n",k,it+1,d/s0/s0);fflush(stdout); if(d<1e-9*s0*s0)break; }
  printf("level %d: %d iterations, last change %.1e\n",k,it+1,d); fflush(stdout); fwrite(h.data(),8,h.size(),o);
  if(k+1<K){ V g(h.size()); for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){int a=i/2,b=(i+1)/2,p=j/2,q=(j+1)/2; g[(size_t)i*(N+1)+j]=.25*(A(h,a,p)+A(h,a,q)+A(h,b,p)+A(h,b,q));} h=g; s0/=2; } }
 fclose(o);
}
