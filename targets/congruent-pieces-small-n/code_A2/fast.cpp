// Curated by Paata Ivanisvili
// stdin: plantri -a lines "N abc,def,..."; passes the lines with at most 3 vertices of degree < K
#include <cstdio>
#include <cstring>
#include <cstdlib>
#include <string>
int main(int c,char**v){int K=atoi(v[1]);static char buf[1<<22];setvbuf(stdin,nullptr,_IOFBF,1<<22);long in=0,out=0;char line[1024];
 while(fgets(line,sizeof line,stdin)){in++;char*p=strchr(line,' ');int low=0,d=0;for(p++;;p++){char ch=*p;if(ch==','||ch=='\n'||ch==0){if(d<K&&++low>3)break;d=0;if(ch!=',')break;}else d++;}
  if(low<=3){fputs(line,stdout);out++;}}
 fprintf(stderr,"read %ld passed %ld\n",in,out);}
