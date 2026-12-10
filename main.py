import os
from bisect import*
f=os.listdir('/input')[-1]
n=next
i=map(int,open('/input/'+f).read().split())
o=open(f'/output/{f[:~1]}out','w')
exec("d=[]\nfor _ in[0]*n(i):j=bisect_left(d,x:=n(i));d[j:j+1]=x,\nprint(len(d),file=o);"*n(i))
