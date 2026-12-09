import json,sys
from PIL import Image,ImageDraw,ImageFont
keys=json.load(open('/workspace/og-audit/nuevas/src/html/index.json'))
out=sys.argv[1] if len(sys.argv)>1 else '/tmp/r.png'
W,H=600,315;C=2
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
rows=(len(keys)+C-1)//C
s=Image.new('RGB',(C*W+(C+1)*20,rows*(H+44)+20),'#ECE9E3');d=ImageDraw.Draw(s)
for i,k in enumerate(keys):
  x=20+(i%C)*(W+20);y=20+(i//C)*(H+44)
  s.paste(Image.open(f'/workspace/og-audit/nuevas/{k}.png').convert('RGB').resize((W,H),Image.LANCZOS),(x,y))
  d.text((x,y+H+10),k+'.png',font=f,fill='#1F2422')
s.save(out)
