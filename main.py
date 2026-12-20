import glob,re;z,=glob.glob('/input/*')
print(sum(map(int,re.findall('took=(\d+)ms',open(z).read()))),file=open('/out'+z[3:-2]+'out','w'))