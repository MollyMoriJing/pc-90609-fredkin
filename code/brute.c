/* C transliteration of brute.py (same encoding and edge generation), used for the larger cases.
   Brute-force count of connected components and mark-free components of the
   periodic colored Fredkin move graph (PC-90609).  Letters 0..s-1 = u_1..u_s, s..2s-1 = d_1..d_s.
   Word = base-(2s) number, digit i = letter at site i.  Usage: ./brute s N */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static uint32_t *par;
static uint32_t findr(uint32_t x){ while(par[x]!=x){ par[x]=par[par[x]]; x=par[x]; } return x; }
static void unite(uint32_t a, uint32_t b){ a=findr(a); b=findr(b); if(a!=b) par[a]=b; }

int main(int argc, char **argv){
  int s = atoi(argv[1]), N = atoi(argv[2]), L = 2*s;
  uint64_t nw = 1; for(int i=0;i<N;i++) nw *= L;
  par = malloc(sizeof(uint32_t)*nw);
  uint8_t *mk = calloc(nw,1);
  for(uint64_t c=0;c<nw;c++) par[c]=(uint32_t)c;
  uint64_t pw[32]; pw[0]=1; for(int i=1;i<N;i++) pw[i]=pw[i-1]*L;
  int w[32], w2[32];
  for(uint64_t c=0;c<nw;c++){
    uint64_t t=c; for(int i=0;i<N;i++){ w[i]=t%L; t/=L; }
    for(int i=0;i<N;i++){
      int a=w[i], b=w[(i+1)%N];
      if(a<s && b>=s && b-s!=a) mk[c]=1;
      if(a<s && b==a+s){
        for(int col=0; col<s; col++) if(col!=a){
          uint64_t c2 = c - (uint64_t)a*pw[i] - (uint64_t)b*pw[(i+1)%N] + (uint64_t)col*pw[i] + (uint64_t)(col+s)*pw[(i+1)%N];
          unite((uint32_t)c,(uint32_t)c2);
        }
        if(N>=3){
          for(int k=0;k<N;k++) w2[k]=w[k];
          int x = w[(i+2)%N];
          w2[i]=x; w2[(i+1)%N]=a; w2[(i+2)%N]=a+s;
          uint64_t c2=0; for(int k=N-1;k>=0;k--) c2 = c2*L + w2[k];
          unite((uint32_t)c,(uint32_t)c2);
        }
      }
    }
  }
  uint8_t *cm = calloc(nw,1); /* per root: 1 = component has a marked word */
  uint64_t ncomp=0, nzero=0;
  for(uint64_t c=0;c<nw;c++){ uint32_t r=findr((uint32_t)c); if(mk[c]) cm[r]=1; }
  for(uint64_t c=0;c<nw;c++){ if(par[c]==c){ ncomp++; if(!cm[c]) nzero++; } }
  printf("s=%d N=%d components=%llu zero_modes=%llu\n", s, N, (unsigned long long)ncomp, (unsigned long long)nzero);
  return 0;
}
