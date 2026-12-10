import os
from bisect import*
f=os.listdir('/input')[0]
n=next
i=map(int,open('/input/'+f).read().split())
w=open('/output/'+f,'w').write
for _ in[0]*n(i):
 d=[]
 for _ in[0]*n(i):
  j=bisect_left(d,x:=n(i));d[j:j+1]=x,
 w(f'{len(d)}\n')
