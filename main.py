import os
from bisect import*
f,=os.listdir('/input')
a=[*map(int,open('/input/'+f).read().split())]
o=open('/output/'+f[:-2]+'out','w')
i=1
while a[i:]:
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:j=bisect_left(t,x);t[j:j+1]=x,
 i+=n;o.write(f'{len(t)}\n')