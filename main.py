import os
from bisect import*
f,=os.listdir('/input')
a=open('/input/'+f)
o=open('/output/'+f[:-2]+'out','w')
next(a)
for n in a:
 t=[]
 for x in map(int,next(a).split()):j=bisect_left(t,x);t[j:j+1]=x,
 o.write(f'{len(t)}\n')