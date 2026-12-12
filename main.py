from bisect import*
from glob import*
for f in glob('/input/*'):
 a=map(int,open(f).read().split());w=open('/output/'+f[7:-2]+'out','w')
 for _ in' '*next(a):
  d=[]
  for _,x in zip(' '*next(a),a):
   j=bisect(d,x-1);d[j:j+1]=x,
  print(len(d),file=w)