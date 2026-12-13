import os
d=os.listdir('/input')[0]
a=open('/input/'+d).read().split()
s='';k=1
while k<len(a):
 w=int(a[k+1])+2;u=w+1;R=int(a[k]);k+=2
 m='#'*u+'##'.join(a[k:k+R])+'#'*u
 k+=R
 f={m.index('S')};v=f;n=0;r=-1
 while f:
  g={p+z for p in f for z in(-1,1,-w,w)if m[p+z]>'#'}-v
  v|=g;n+=1;f=g
  if'E'in{m[q]for q in g}:r=n;break
 s+=f'{r}\n'
open('/output/'+d[:-2]+'out','w').write(s)
