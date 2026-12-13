import os;c,=os.listdir('/input');f=iter(open('/input/'+c).read().split());u=open('/output/'+c[:-2]+'out','w')
for _ in range(int(next(f))):
 n,h=int(next(f)),int(next(f))+1;e=' '*h+' '.join(next(f)for _ in range(n))+' '*h;r=[e.find('S')];s={r[0]:0}
 for i in r:
  for z in i+1,i-1,i+h,i-h:
   if e[z]>'#'and z not in s:s[z]=s[i]+1;r+=[z]
 print(s.get(e.find('E'),-1),file=u)
