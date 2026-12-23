// Curated by Paata Ivanisvili
// Adapted (parameters a, b on the command line; collapse threshold relaxed) from targets/cantor-sums-2/code_A/search_words.cpp.
// Floating-point search, NOT part of any proof: the deleted-cell list it produces is checked by verify_ab.cpp, which searches
// its own words in outward-rounded interval arithmetic.
// Start with all cells [S_i,S_{i+1}] x [X_j,X_{j+1}] (coordinates s, x = (t+s)/(1+s)); delete every cell for which no subdivision into at most
// 4^MAXSPLIT boxes with words of length <= MAXLEN into the remaining cells is found; repeat until nothing is deleted.
//   g++ -O3 -fopenmp -o search_words_ab search_words_ab.cpp ;  OMP_NUM_THREADS=1 ./search_words_ab S0 S1 X0 X1 NU NX BL MAXSPLIT MAXLEN out.txt a b minfrac
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
#include <ctime>
using namespace std;
static double a=0.2826,b=0.3755;
static vector<double> S,X; static vector<unsigned char> L; static vector<int> P;
static int NU,NX,BL,MAXSPLIT,MAXLEN; static double MARG=1e-9; static double EXT=1.0;
struct Map{double c,al,be,de;};                 // (s,t) -> (c s, al t + be s + de)
struct Box{double s1,s2,x1,x2;};
static inline double xx(const Map&m,double s,double x){ double t=x*(1+s)-s; return (m.al*t+m.be*s+m.de+m.c*s)/(1+m.c*s); }
static void img(const Map&m,const Box&z,Box&y){ y.s1=m.c*z.s1;y.s2=m.c*z.s2; double u=xx(m,z.s1,z.x1),v=xx(m,z.s2,z.x1); y.x1=min(u,v); u=xx(m,z.s1,z.x2);v=xx(m,z.s2,z.x2); y.x2=max(u,v);}
static int cnt(int i,int j1,int j2){ return P[(size_t)i*(NX+1)+j2]-P[(size_t)i*(NX+1)+j1]; }   // live cells j1<=j<j2 in row i
static bool inL(const Box&z){
  if(z.s1<S[0]+MARG||z.s2>S[NU]-MARG||z.x1<X[0]+MARG||z.x2>X[NX]-MARG) return false;
  int i1=int(upper_bound(S.begin(),S.end(),z.s1-MARG)-S.begin())-1,i2=int(lower_bound(S.begin(),S.end(),z.s2+MARG)-S.begin())-1;
  int j1=int(upper_bound(X.begin(),X.end(),z.x1-MARG)-X.begin())-1,j2=int(lower_bound(X.begin(),X.end(),z.x2+MARG)-X.begin())-1;
  i1=max(i1,0);i2=min(i2,NU-1);j1=max(j1,0);j2=min(j2,NX-1);
  for(int i=i1;i<=i2;i++) if(cnt(i,j1,j2+1)!=j2-j1+1) return false; return true; }
static thread_local int outl; static bool DBG=false;
// The moves on C_a and on C_b commute; intermediate s may leave the grid range by a factor EXT (only the end point must lie in L).
static bool dfs(const Box&z,const Map&m,int len,int maxlen,char*W){
  Box y; img(m,z,y);
  if(len>0&&inL(y)){ outl=len; return true; } if(len>=maxlen) return false;
  if(y.x1<=0||y.x2>=1||y.x2-y.x1>X[NX]-X[0]) return false;
  if(y.s2/a<S[NU]*EXT-MARG){ Map q={m.c/a,m.al/a,m.be/a,m.de/a}; W[len]='0'; if(dfs(z,q,len+1,maxlen,W)) return true; q.de=(m.de-1+a)/a; W[len]='1'; if(dfs(z,q,len+1,maxlen,W)) return true; }
  if(y.s1*b>S[0]/EXT+MARG){ Map q={m.c*b,m.al,m.be,m.de}; W[len]='2'; if(dfs(z,q,len+1,maxlen,W)) return true; q.be=m.be+m.c*(1-b); W[len]='3'; if(dfs(z,q,len+1,maxlen,W)) return true; }
  return false; }
static bool word(const Box&z,string&out,int ml){ Map id={1,1,0,0}; char W[64];
  for(int m=2;m<=ml;m+=(m<4?1:5)) if(dfs(z,id,0,m,W)){ out+="w"; out.append(W,outl); return true; } return false; }
static bool sub(const Box&z,int split,string&out){            // inside one cell
  if(word(z,out,MAXLEN)) return true; if(split>=MAXSPLIT){ if(DBG){ printf("   failing sub-box s [%.8f,%.8f] x [%.8f,%.8f]\n",z.s1,z.s2,z.x1,z.x2); fflush(stdout);} return false; }
  double sm=0.5*(z.s1+z.s2),xm=0.5*(z.x1+z.x2); Box q[4]={{z.s1,sm,z.x1,xm},{z.s1,sm,xm,z.x2},{sm,z.s2,z.x1,xm},{sm,z.s2,xm,z.x2}};
  out+="q"; for(auto&c:q) if(!sub(c,split+1,out)) return false; return true; }
static void block(int i1,int i2,int j1,int j2,string&out,vector<int>&bad){   // cells i1<=i<i2, j1<=j<j2 (same number of rows and columns)
  bool any=false; for(int i=i1;i<i2&&!any;i++) any=cnt(i,j1,j2)>0; if(!any){ out+="d"; return; }
  Box z={S[i1],S[i2],X[j1],X[j2]};
  if(i2-i1==1){ size_t l=out.size(); if(!sub(z,0,out)){ out.resize(l); out+="d"; bad.push_back(i1*NX+j1); } return; }
  if(word(z,out,9)) return; int im=(i1+i2)/2,jm=(j1+j2)/2; out+="q";
  block(i1,im,j1,jm,out,bad); block(i1,im,jm,j2,out,bad); block(im,i2,j1,jm,out,bad); block(im,i2,jm,j2,out,bad); }
int main(int argc,char**argv){
  double S0=atof(argv[1]),S1=atof(argv[2]),X0=atof(argv[3]),X1=atof(argv[4]); NU=atoi(argv[5]);NX=atoi(argv[6]);BL=atoi(argv[7]);MAXSPLIT=atoi(argv[8]);MAXLEN=atoi(argv[9]);
  const char*fn=argv[10]; a=atof(argv[11]); b=atof(argv[12]); double MINFRAC=atof(argv[13]); if(argc>14) EXT=atof(argv[14]);
  S.resize(NU+1);X.resize(NX+1);
  for(int i=0;i<=NU;i++) S[i]=round(S0*exp(log(S1/S0)*i/NU)*1e6)/1e6; for(int j=0;j<=NX;j++) X[j]=X0+(X1-X0)*j/NX;
  L.assign((size_t)NU*NX,1);P.assign((size_t)NU*(NX+1),0);
  int n1=NU/BL,n2=NX/BL;
  for(int r=1;r<=200;r++){
    for(int i=0;i<NU;i++){P[(size_t)i*(NX+1)]=0;for(int j=0;j<NX;j++)P[(size_t)i*(NX+1)+j+1]=P[(size_t)i*(NX+1)+j]+L[(size_t)i*NX+j];}
    if(getenv("SAMPLE")){ int Q=atoi(getenv("SAMPLE")); unsigned long long g=88172645463325252ULL; int bad=0; clock_t t0=clock(); vector<pair<double,double>> F;
      for(int q=0;q<Q;q++){ g^=g<<13; g^=g>>7; g^=g<<17; int i=(g>>8)%NU,j=(g>>40)%NX; string o; Box z={S[i],S[i+1],X[j],X[j+1]}; if(!sub(z,0,o)){ bad++; F.push_back({S[i],X[j]}); } }
      printf("sample of %d cells: %d without covering (%.5f), %.0f s; first failures:",Q,bad,bad/(double)Q,(clock()-t0)/(double)CLOCKS_PER_SEC); sort(F.begin(),F.end()); for(size_t k=0;k<F.size()&&k<24;k++) printf(" (%.3f,%.4f)",F[k].first,F[k].second); printf("\n"); return 0; }
    vector<string> C(n1*n2); vector<vector<int>> D(n1*n2);
    #pragma omp parallel for schedule(dynamic,1)
    for(int k=0;k<n1*n2;k++){ int i=k/n2,j=k%n2; clock_t c0=clock(); block(i*BL,(i+1)*BL,j*BL,(j+1)*BL,C[k],D[k]);
      if(getenv("PROG")){ double dt=(clock()-c0)/(double)CLOCKS_PER_SEC; if(dt>atof(getenv("PROG"))) { printf("   round %d block (s %.4f, x %.4f): %.1f s, %zu cells deleted\n",r,S[i*BL],X[j*BL],dt,D[k].size()); fflush(stdout); } } }
    if(getenv("DUMP_R")&&r==atoi(getenv("DUMP_R"))){ printf("   round %d deleted cells (s,x):",r); int c=0; for(auto&v:D) for(int id:v) if(c++<60) printf(" (%.4f,%.4f)",S[id/NX],X[id%NX]); printf("\n"); }
    if(getenv("DUMP_S")){ double ds=atof(getenv("DUMP_S")); printf("   deleted near s=%.3f:",ds); for(auto&v:D) for(int id:v){ int i=id/NX,j=id%NX; if(fabs(log(S[i]/ds))<0.012) printf(" (%.4f,%.4f)",S[i],X[j]); } printf("\n"); }
    if(getenv("DBG_R")&&r==atoi(getenv("DBG_R"))){ DBG=true; double ds=atof(getenv("DBG_S")),dx=atof(getenv("DBG_X")); for(int i=0;i<NU;i++) for(int j=0;j<NX;j++) if(S[i]<=ds&&ds<S[i+1]&&X[j]<=dx&&dx<X[j+1]){ string o; Box z={S[i],S[i+1],X[j],X[j+1]}; printf("   debug cell s [%.6f,%.6f] x [%.6f,%.6f] live %d\n",S[i],S[i+1],X[j],X[j+1],(int)L[(size_t)i*NX+j]); printf("   result %d\n",(int)sub(z,0,o)); } DBG=false; }
    long del=0; for(auto&v:D) for(int id:v){ L[id]=0; del++; }
    long tot=0;int minrow=NX; for(int i=0;i<NU;i++){int c=0;for(int j=0;j<NX;j++)c+=L[(size_t)i*NX+j];tot+=c;minrow=min(minrow,c);}
    printf("round %d deleted %ld remaining %ld (%.4f) min row %d\n",r,del,tot,tot/double((double)NU*NX),minrow);
    { vector<pair<int,int>> rc; for(int i=0;i<NU;i++){int c=0;for(int j=0;j<NX;j++)c+=L[(size_t)i*NX+j];rc.push_back({c,i});} sort(rc.begin(),rc.end());
      printf("   thinnest rows (count, s):"); for(int k=0;k<6;k++) printf(" (%d, %.5f)",rc[k].first,S[rc[k].second]); printf("\n"); }
    fflush(stdout);
    if(tot<MINFRAC*NU*NX){printf("collapsing\n");return 1;}   // empty rows are allowed (see SKETCH.md)
    if(del==0){ long nw=0,bytes=0; int ml=0; for(auto&o:C){int k=0;for(char ch:o){if(ch=='w'){nw++;k=0;}else if(ch=='q'||ch=='d')k=0;else ml=max(ml,++k);}bytes+=o.size();}
      printf("STABLE: words %ld, characters %ld, longest word %d\n",nw,bytes,ml);
      FILE*f=fopen(fn,"w"); fprintf(f,"%d %d %d\n",NU,NX,BL); for(int i=0;i<=NU;i++) fprintf(f,"%ld ",lround(S[i]*1e6)); fprintf(f,"\n");
      long nd=0; for(auto v:L) nd+=!v; fprintf(f,"%ld\n",nd); for(int i=0;i<NU;i++) for(int j=0;j<NX;j++) if(!L[(size_t)i*NX+j]) fprintf(f,"%d %d\n",i,j);
      for(auto&o:C) fprintf(f,"%s\n",o.c_str()); fclose(f); return 0; } }
  return 1; }
