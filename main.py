# Patience sorting: d[k] = smallest tail of an increasing subsequence of length k+1
import os
from bisect import*
f=os.listdir('/input')[0]
n=next
i=map(int,open('/input/'+f).read().split())
o=open(f'/output/{f[:-2]}out','w')
exec("d=[]\nfor _ in[0]*n(i):j=bisect_left(d,x:=n(i));d[j:j+1]=x,\nprint(len(d),file=o);"*n(i))
