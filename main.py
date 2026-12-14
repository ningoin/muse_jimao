import os
from bisect import*
e=os.environ.get;i=e('MAKEFUN_INPUT_DIR','/input');o=e('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0];a=[*map(int,open(i+'/'+f).read().split())];r=[];p=1
for _ in[0]*a[0]:
 n=a[p];p+=1;t=[]
 for x in a[p:p+n]:
  j=bisect_left(t,x)
  if j<len(t):t[j]=x
  else:t+=x,
 p+=n;r+=len(t),
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(map(str,r)))
