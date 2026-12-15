import sys,os
from PIL import Image,ImageDraw
D=sys.argv[1]
groups=[l.split(':') for l in sys.argv[2].split(';')]
W,H=150,267
for gname,ids in groups:
    ids=ids.split()
    sheet=Image.new('RGB',(W*len(ids),H+18),'black'); d=ImageDraw.Draw(sheet)
    for k,i in enumerate(ids):
        p=f'{D}/thumbs/{i}.jpg'
        if not os.path.exists(p): continue
        im=Image.open(p).convert('RGB'); w,h=im.size
        tw=int(h*9/16)
        if tw<w: im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
        im=im.resize((W,H)); sheet.paste(im,(k*W,18)); d.text((k*W+3,3),i,fill='yellow')
        d.rectangle([k*W,18+int(H*0.67),k*W+W,18+H],outline='red')
    sheet.save(f'{D}/thumbs/_c_{gname}.jpg',quality=80)
