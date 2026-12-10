from bisect import*
from glob import*
f=glob('/input/*')[0]
a=map(int,open(f).read().split())
o=open('/output/'+f[7:-2]+'out','w')
for _ in[0]*next(a):
 t=[]
 for x in map(next,[a]*next(a)):i=bisect(t,x-1);t[i:i+1]=x,
 print(len(t),file=o)
