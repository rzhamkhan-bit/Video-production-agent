import sys,subprocess,numpy as np,time
sys.path.insert(0,'.')
import scenes
a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
buf=np.zeros((1920,1080,3),np.uint8);t0=time.time()
for f in range(a,b):
    scenes.frame(f,buf);p.stdin.write(buf.tobytes())
p.stdin.close();p.wait();print(out,b-a,'frames',round(time.time()-t0,1),'s')
