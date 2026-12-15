import sys
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1]; suffix=sys.argv[2]; out=sys.argv[3]
scenes=[l.split()[0] for l in open(D+'/picks.txt')]
ids={l.split()[0]:(l.split()[1],l.split()[2]) for l in open(D+'/picks.txt')}
W,H,C=180,320,8
try: font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',15)
except: font=None
rows=(len(scenes)+C-1)//C
sheet=Image.new('RGB',(W*C,(H+24)*rows),(20,20,20)); d=ImageDraw.Draw(sheet)
for k,s in enumerate(scenes):
    im=Image.open(f'{D}/frames/{s}{suffix}.jpg').convert('RGB'); w,h=im.size
    tw=int(h*9/16)
    if tw<w: im=im.crop(((w-tw)//2,0,(w-tw)//2+tw,h))
    im=im.resize((W,H)); x,y=(k%C)*W,(k//C)*(H+24)
    ov=Image.new('RGBA',(W,H-int(H*0.67)),(0,0,0,140)); im.paste(ov,(0,int(H*0.67)),ov)
    sheet.paste(im,(x,y+24))
    d.text((x+4,y+4),f"{s}{suffix} {ids[s][1 if suffix else 0]}",fill='white',font=font)
sheet.save(out,quality=85)
