import pickle,glob,sys; sys.path[:0]=['core']; from gb import sheet; from PIL import Image
L=sorted(x for f in glob.glob('out/alb*.pkl') for x in pickle.load(open(f,'rb')))
for a,part in enumerate((L[:len([x for x in L if x[1][0]=='0'])],[x for x in L if x[1][0]=='1'])): sheet([(n,Image.frombytes('RGB',(160,144),b)) for _,n,b in part],sys.argv[1]+'/alb%d.png'%a,8)
