import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
B='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'; M='/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
def trim(p):
    im=Image.open(p).convert('RGB'); bg=Image.new('RGB',im.size,'white')
    bb=ImageChops.difference(im,bg).convert('L').point(lambda v:255 if v>20 else 0).getbbox()
    return im.crop((max(0,bb[0]-14),max(0,bb[1]-14),min(im.width,bb[2]+14),min(im.height,bb[3]+14)))
def make(out,pages,l1,l2,sub,cta,bg,bg2,title_c,sub_c,badge_c,cta_c,cta_t):
    W,H=1000,1500
    c=Image.new('RGB',(W,H),bg)
    g=Image.new('L',(W,H),0); ImageDraw.Draw(g).ellipse((100,350,900,1250),fill=90); g=g.filter(ImageFilter.GaussianBlur(160))
    c=Image.composite(Image.new('RGB',(W,H),bg2),c,g); d=ImageDraw.Draw(c)
    def ct(t,y,f,fill):
        w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
    d.rounded_rectangle((380,48,620,128),radius=40,fill=badge_c); ct('FREE',52,ImageFont.truetype(B,58),(255,255,255))
    for t,y in ((l1,150),(l2,240)):
        s=78
        while ImageFont.truetype(B,s).getlength(t)>920: s-=2
        ct(t,y,ImageFont.truetype(B,s),title_c)
    s=36
    while ImageFont.truetype(M,s).getlength(sub)>900: s-=1
    ct(sub,348,ImageFont.truetype(M,s),sub_c)
    ims=[trim(p) for p in pages]
    def card(im,w,ang):
        im=im.resize((w,int(w*im.height/im.width)),Image.LANCZOS)
        r=im.convert('RGBA').rotate(ang,expand=True,resample=Image.BICUBIC)
        sh=Image.new('RGBA',r.size,(0,0,0,0)); sh.paste((0,0,0,110),mask=r.split()[3]); sh=sh.filter(ImageFilter.GaussianBlur(14)); return r,sh
    r,sh=card(ims[1],430,-6); x=W-30-r.width; c.paste(sh,(x+10,486),sh); c.paste(r,(x,470),r)
    r,sh=card(ims[0],560,3); x=(W-r.width)//2-60; y=540
    if y+r.height>1250: 
        r,sh=card(ims[0].resize((560,int(560*ims[0].height/ims[0].width))).crop((0,0,560,int(560*1.2))),560,3)
    c.paste(sh,(x+10,y+16),sh); c.paste(r,(x,y),r)
    d=ImageDraw.Draw(c)
    d.rounded_rectangle((250,1275,750,1365),radius=45,fill=cta_c); ct(cta,1285,ImageFont.truetype(B,50),cta_t)
    logo=Image.open('/home/claude/pinref/ref-logo.png').convert('RGBA'); lw=200; logo=logo.resize((lw,int(lw*logo.height/logo.width)))
    c.paste(logo,((W-lw)//2,1395),logo); c.save(out,quality=92)
gold=(240,206,120)
make('/home/claude/pins_out/Free_Game_Night_pin.jpg',['/tmp/fr_Christmas_Game_Night_Pack-1.png','/tmp/fr_Christmas_Game_Night_Pack-3.png'],
 'Christmas Game Night','Printable','Would You Rather · Who Am I? · Adults & Teens','Download free',(150,22,34),(185,38,50),(255,255,255),gold,(22,82,58),gold,(120,18,28))
make('/home/claude/pins_out/Free_Memory_Cards_Seniors_pin.jpg',['/tmp/fr_Christmas_Memories_for_Seniors-1.png','/tmp/fr_Christmas_Memories_for_Seniors-2.png'],
 'Christmas Memory Cards','for Seniors','12 large-print cards to share a gentle conversation','Free printable',(238,228,212),(248,242,232),(40,70,55),(150,95,40),(176,30,43),(40,90,65),(255,255,255))
make('/home/claude/pins_out/Free_Christmas_Word_Search_pin.jpg',['/tmp/fr_Christmas_Word_Search-2.png','/tmp/fr_Christmas_Word_Search-3.png'],
 'Christmas Word Search','Printable','Large print · 2 puzzles · Answer key included','Download free',(22,82,58),(38,110,80),(255,255,255),gold,(200,32,48),gold,(22,60,42))
