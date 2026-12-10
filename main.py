import glob,bisect
f,=glob.glob('/input/*')
a=map(int,open(f).read().split()).__next__
w=open(f.replace('in','out'),'w').write
for _ in[0]*a():
 d=[]
 for _ in[0]*a():x=a();j=bisect.bisect_left(d,x);d[j:j+1]=x,
 w(f'{len(d)}\n')