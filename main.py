import os
import bisect
g,=os.listdir('/input')
i=open('/input/'+g)
w=open('/output/'+g[:-2]+'out','w')
next(i)
for n in i:
 t=[]
 for y in map(int,next(i).split()):t[bisect.bisect_left(t,y):bisect.bisect_left(t,y)+1]=y,
 print(len(t),file=w)