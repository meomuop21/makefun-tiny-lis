import os
from bisect import*
i,o=[os.getenv('MAKEFUN_'+k+'_DIR','/'+k.lower())for k in('INPUT','OUTPUT')]
f=os.listdir(i)[0]
a=[*map(int,open(i+'/'+f).read().split())]
w=open(o+'/'+f[:-2]+'out','w')
p=1
for _ in[0]*a[0]:
 n=a[p];p+=1;d=[]
 for v in a[p:p+n]:d[(j:=bisect_left(d,v)):j+1]=v,
 p+=n;print(len(d),file=w)
