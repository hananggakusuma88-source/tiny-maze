import glob
p,=glob.glob('/input/*');l=open(p).read().split();o=open(p.replace('in','out'),'w');i=1
while i<len(l):
 r,c=map(int,l[i:i+2]);g='#'.join(l[i+2:i+r+2]);i+=r+2;w=c+1;m=sum(1<<j for j,x in enumerate(g)if'#'<x);f=1<<g.index('S');e=1<<g.index('E');d=0
 while f and e&m:f=(f*2|f//2|f<<w|f>>w)&m;m&=~f;d+=1
 print(d if f else-1,file=o)
