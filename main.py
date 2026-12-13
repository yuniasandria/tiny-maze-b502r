import glob
for f in glob.glob('/input/*'):
 t=open(f).read().split();i=1;w=open(f'/output/{f[7:-2]}out','w')
 while t[i:]:
  R,C=map(int,t[i:i+2]);i+=2;g='#'.join(t[i:i+R])+'##'*C;i+=R
  d={g.find('S'):0};q=[*d]
  for p in q:
   for n in p-1,p+1,p+~C,p-~C:
    if(g[n]>'#')>(n in d):q+=n,;d[n]=-~d[p]
  print(d.get(g.find('E'),-1),file=w)