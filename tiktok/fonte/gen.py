import subprocess,numpy as np,json,sys
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b='ExtraBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{b}.otf',s)
spec=json.load(open(sys.argv[1]));shots=spec['shots'];FPS=30
imgs={}
def load(f):
    if f not in imgs: imgs[f]=Image.open(f).convert('RGB').resize((1536,1920),Image.LANCZOS)
    return imgs[f]
def fit(d,s,size,b,maxw=960):
    while d.textlength(s,font=F(size,b))>maxw: size-=2
    return size
def text_c(d,y,s,size,fill=(255,255,255),b='ExtraBold'):
    size=fit(d,s,size,b,1000);f=F(size,b);w=d.textlength(s,font=f);x=(1080-w)/2
    for dx,dy in((3,3),(0,4)): d.text((x+dx,y+dy),s,font=f,fill=(0,0,0,170))
    d.text((x,y),s,font=f,fill=fill)
def pill(d,y,s,size):
    size=fit(d,s,size,'ExtraBold',940);f=F(size);w=d.textlength(s,font=f);x=(1080-w)/2
    d.rounded_rectangle((x-28,y-14,x+w+28,y+size+22),radius=22,fill=(255,196,0))
    d.text((x,y),s,font=f,fill=(13,13,13))
Y=(255,196,0);W=(255,255,255)
def frame(i,t):
    sh=shots[i];D=sh['d'];im=load(sh['f']);u=t/D
    x=int(456*(u if i%2==0 else 1-u)); z=1+0.05*u
    im=im.crop((x,0,x+1080,1920)); w,h=int(1080/z),int(1920/z)
    im=im.crop(((1080-w)//2,(1920-h)//2,(1080-w)//2+w,(1920-h)//2+h)).resize((1080,1920))
    o=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(o)
    if sh.get('hook'):
        d.rectangle((0,0,1080,720),fill=(0,0,0,110)); y=200
        for txt,sz,col in sh['hook']:
            text_c(d,y,txt,sz,Y if col=='y' else W, 'ExtraBold' if sz>60 else 'Bold'); y+=int(sz*1.25)
        text_c(d,1780,spec.get('foot','Imagens ilustrativas'),30,(235,235,235),'Medium')
    elif sh.get('end'):
        d.rectangle((0,560,1080,1380),fill=(0,0,0,150))
        text_c(d,660,sh['end'],88); pill(d,820,sh.get('cta','Comenta CASA'),72)
        text_c(d,1000,'Minha Casa Minha Vida',52,W,'SemiBold')
        text_c(d,1070,'Quixadá · Canindé · Maracanaú · Maranguape',36,(235,235,235),'Medium')
        text_c(d,1220,spec.get('disc','Imagens ilustrativas. Sujeito à aprovação da Caixa.'),28,(220,220,220),'Medium')
    elif sh.get('l'):
        pill(d,1480,sh['l'],64)
        if sh.get('s'):
            sz=fit(d,sh['s'],48,'Bold',1000);w=d.textlength(sh['s'],font=F(sz,'Bold'))
            d.rounded_rectangle(((1080-w)/2-24,1588,(1080+w)/2+24,1600+sz+22),radius=18,fill=(13,13,13,190))
            text_c(d,1600,sh['s'],48,W,'Bold')
    return np.asarray(Image.alpha_composite(im.convert('RGBA'),o).convert('RGB'))
starts=[];t=0
for s in shots: starts.append(t); t+=s['d']
total=t
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-stream_loop','-1','-i','/tmp/pr/m.wav','-t',str(total),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-af',f'afade=t=out:st={total-1.5}:d=1.5','-movflags','+faststart',spec['out']],stdin=subprocess.PIPE)
for k in range(int(total*FPS)):
    tt=k/FPS; i=max(j for j in range(len(shots)) if starts[j]<=tt)
    p.stdin.write(frame(i,tt-starts[i]).tobytes())
p.stdin.close();p.wait();print(spec['out'],total)
