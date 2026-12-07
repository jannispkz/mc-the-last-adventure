import os,sys
from PIL import Image
S=os.environ['S'];n=sys.argv[1:];ims=[Image.open(f'{S}/{x}').convert('RGB').resize((800,450)) for x in n];c=2;r=(len(n)+1)//2
g=Image.new('RGB',(1600,450*r))
for i,m in enumerate(ims): g.paste(m,((i%2)*800,(i//2)*450))
g.save(S+'/c.png')
