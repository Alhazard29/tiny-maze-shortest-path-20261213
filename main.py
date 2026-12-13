import glob,os;os.umask(18)
f=glob.glob('/input/*')[0];a=open(f).read().split()[1:];w=open('/output/'+f[7:-2]+'out','w')
while a:
 R,C=map(int,a[:2]);g='#'.join(a[2:R+2])+'#'*-~C;a=a[R+2:];e=g.find('E');v=q={g.find('S')};d=0
 while q and e not in q:d+=1;q={p+u for p in q for u in(-1,1,~C,-~C)if g[p+u]>'#'}-v;v|=q
 print(d if q else-1,file=w)