import sys; sys.path[:0]=['test','core']; from look import *; from PIL import Image
S=['title@300:start*6,-*200','1:07@200','0:00@460:right*50,a*18','1:00@200','1:01@200','1:16@200','0:01@460:right*50,a*20','0:02@460:b*4,-*8','0:0a','0:12','0:04','0:20@400']
if __name__=='__main__':
    with ProcessPoolExecutor(8) as e: L=[i for _,i in e.map(one,S)]
    import subprocess; subprocess.check_call([sys.executable,'test/bosspics.py',ROM,'out/bosspics.png']); B=Image.open('out/bosspics.png'); L+=[B.crop((q*160,0,q*160+160,144)) for q in range(4)]
    G=Image.new('RGB',(4*328+8,4*296+8),(24,24,24))
    for k,i in enumerate(L): G.paste(i.resize((320,288),0),(k%4*328+8,k//4*296+8))
    G.save(sys.argv[1])
