import cv2,numpy as np,glob,os
fs=sorted(glob.glob('fr7/*.jpg')); ims=[cv2.imread(f) for f in fs]
sm=[cv2.resize(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(195,390)) for i in ims]
d=[0]+[float(np.mean(cv2.absdiff(sm[i],sm[i-1]))) for i in range(1,len(sm))]
cuts=[i for i in range(1,len(d)-1) if d[i]>25 and d[i-1]<5 and d[i+1]<5 and i<150]
print('cortes',[(c,round(d[c],1)) for c in cuts])
out=[]; 
for i,im in enumerate(ims):
    if i in cuts:
        a,b=ims[i-1],im; n=10 if d[i]>25 else 7
        for k in range(1,n):
            t=k/n; t=t*t*(3-2*t); out.append(cv2.addWeighted(a,1-t,b,t,0))
    out.append(im)
os.makedirs('fr6',exist_ok=True)
for j,im in enumerate(out): cv2.imwrite(f'fr6/{j:05d}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,92])
print(len(out),'quadros', round(len(out)/30,2),'s')
