o=open
from os import*
I=getenv('MAKEFUN_INPUT_DIR','/input')
O=getenv('MAKEFUN_OUTPUT_DIR','/output')
n=listdir(I)[0]
t=o(I+'/'+n).read().split()[1:];a='';h='#'
while t:
 R,C=map(int,t[:2]);r=t[2:2+R];t=t[2+R:]
 w=C+1;g=[*h.join(r)+h*w];i=g.index
 e=i('E');f={i('S')};d=0
 while f and e not in f:
  for i in f:g[i]=h
  f={i+s for i in f for s in(1,-1,w,-w)if g[i+s]!=h}
  d+=1
 a+=f'{d*(e in f)or-1}\n'
o(f'{O}/{n[:-3]}.out','w').write(a)
