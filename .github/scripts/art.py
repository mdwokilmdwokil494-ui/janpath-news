from PIL import Image,ImageDraw,ImageFont
import math,sys
W,H=1600,900
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
WH=(245,245,240);Y=(250,196,60);R=(224,82,70);G=(80,170,110);B=(70,140,215);K=(25,30,45);GR=(150,160,175);BR=(160,110,70)
def box(g,x0,y0,x1,y1,c,r=18): g.rounded_rectangle([x0,y0,x1,y1],r,fill=c)
def circ(g,x,y,r,c): g.ellipse([x-r,y-r,x+r,y+r],fill=c)
def line(g,p,c,w=24): g.line(p,fill=c,width=w,joint='curve')
def poly(g,p,c): g.polygon(p,fill=c)
def txt(g,x,y,s,n,c=WH,a='mm'): g.text((x,y),s,font=F(n),fill=c,anchor=a)
# every icon is drawn around centre (cx,cy), about 600x520
def plane(g,x,y):
    box(g,x-260,y-45,x+240,y+45,WH,45); poly(g,[(x-40,y-30),(x-170,y-260),(x-70,y-260),(x+110,y-30)],GR); poly(g,[(x-40,y+30),(x-170,y+260),(x-70,y+260),(x+110,y+30)],GR); poly(g,[(x-250,y-20),(x-300,y-150),(x-230,y-150),(x-150,y-30)],R)
    for i in range(6): circ(g,x-80+i*45,y-8,11,B)
def saf(g,x,y): plane(g,x,y); poly(g,[(x+150,y+90),(x+290,y+110),(x+250,y+250),(x+140,y+220)],G); line(g,[(x+160,y+220),(x+260,y+130)],WH,10)
def court(g,x,y):
    poly(g,[(x-300,y-130),(x,y-270),(x+300,y-130)],WH); box(g,x-290,y-125,x+290,y-90,GR,6)
    for i in range(5): box(g,x-260+i*120,y-80,x-210+i*120,y+180,WH,8)
    box(g,x-300,y+185,x+300,y+240,GR,8)
def judges(g,x,y):
    court(g,x,y)
    for i in range(3): circ(g,x-120+i*120,y+80,34,Y); box(g,x-165+i*120,y+118,x-75+i*120,y+185,K,20)
def parliament(g,x,y):
    g.pieslice([x-150,y-260,x+150,y+40],180,360,fill=Y); line(g,[(x,y-300),(x,y-260)],WH,10); box(g,x-300,y-110,x+300,y-70,WH,6)
    for i in range(9): box(g,x-285+i*68,y-60,x-255+i*68,y+170,WH,4)
    box(g,x-320,y+180,x+320,y+240,GR,8)
def seed(g,x,y):
    box(g,x-170,y-80,x+170,y+250,BR,60); box(g,x-120,y-130,x+120,y-70,(130,90,60),20); txt(g,x,y+90,'SEEDS',70)
    line(g,[(x,y-130),(x,y-260)],G,18); g.ellipse([x,y-290,x+130,y-200],fill=G); g.ellipse([x-130,y-260,x,y-170],fill=G)
def exam(g,x,y):
    poly(g,[(x,y-250),(x+290,y-130),(x,y-10),(x-290,y-130)],WH); box(g,x-140,y-60,x+140,y+60,GR,30); line(g,[(x+230,y-130),(x+230,y+70)],Y,12); circ(g,x+230,y+85,24,Y)
    box(g,x-160,y+120,x-30,y+250,R); box(g,x+30,y+120,x+160,y+250,R); box(g,x+55,y+135,x+75,y+235,WH,4); box(g,x+115,y+135,x+135,y+235,WH,4)
def fog(g,x,y):
    plane(g,x,y-80)
    for i,o in enumerate((60,130,200,-190)): box(g,x-330+(i%2)*60,y+o,x+250+(i%2)*60,y+o+38,GR,19)
def metro(g,x,y):
    box(g,x-200,y-260,x+200,y+160,B,70); box(g,x-150,y-200,x-15,y-40,WH); box(g,x+15,y-200,x+150,y-40,WH); circ(g,x-110,y+70,32,Y); circ(g,x+110,y+70,32,Y)
    line(g,[(x-110,y+170),(x-220,y+280)],GR,18); line(g,[(x+110,y+170),(x+220,y+280)],GR,18)
def chat(g,x,y):
    box(g,x+30,y-290,x+300,y-130,G,50); poly(g,[(x+80,y-140),(x+60,y-80),(x+140,y-135)],G)
    for i in range(3): circ(g,x+105+i*60,y-210,18,WH)
def metrochat(g,x,y): metro(g,x-70,y+10); chat(g,x+20,y)
def cctv(g,x,y):
    line(g,[(x+200,y-240),(x+200,y+260)],GR,30); poly(g,[(x-230,y-230),(x+130,y-190),(x+120,y-70),(x-240,y-110)],WH); circ(g,x-240,y-170,55,K); circ(g,x-240,y-170,25,R); line(g,[(x+100,y-130),(x+200,y-120)],GR,24)
    for dx in (-190,0): circ(g,x+dx,y+100,90,G); box(g,x+dx-14,y+170,x+dx+14,y+260,BR,4)
def voter(g,x,y):
    box(g,x-220,y-40,x+220,y+250,B); box(g,x-120,y-70,x+120,y-30,K,8); poly(g,[(x-90,y-270),(x+120,y-240),(x+90,y-50),(x-110,y-50)],WH); line(g,[(x-50,y-160),(x-5,y-110),(x+75,y-200)],G,28)
def waves(g,x,y):
    for k in range(3):
        line(g,[(x-330+i*30,y+k*55+math.sin(i/2)*18) for i in range(23)],B,16)
def sub(g,x,y):
    g.ellipse([x-280,y-90,x+240,y+110],fill=GR); box(g,x-60,y-190,x+80,y-70,GR,30); line(g,[(x+20,y-190),(x+20,y-260),(x+80,y-260)],GR,20); poly(g,[(x+230,y+10),(x+310,y-80),(x+310,y+100)],R)
    for i in range(4): circ(g,x-170+i*100,y+10,28,Y)
    waves(g,x,y+170)
def auv(g,x,y):
    box(g,x-280,y-60,x+220,y+70,Y,65); poly(g,[(x+200,y-10),(x+300,y-90),(x+300,y+100)],R); circ(g,x-200,y,30,K); line(g,[(x-270,y-240),(x+260,y-240)],B,16); waves(g,x,y+150)
    for i in range(3): circ(g,x-260+i*30,y-110-i*35,14+i*3,WH)
def ship(g,x,y):
    poly(g,[(x-310,y+40),(x+320,y+40),(x+230,y+170),(x-250,y+170)],GR); box(g,x-120,y-70,x+110,y+40,WH,8); box(g,x-40,y-170,x+50,y-70,WH,8); line(g,[(x,y-170),(x,y-280)],WH,10); line(g,[(x-210,y+10),(x-300,y-50)],GR,22); waves(g,x,y+200)
def radar(g,x,y):
    ship(g,x-40,y+20)
    for r in (70,130,190): g.arc([x+60-r,y-240-r,x+60+r,y-240+r],300,30,fill=Y,width=18)
def tanker(g,x,y):
    ship(g,x,y+20); poly(g,[(x+90,y-270),(x+200,y-240),(x+90,y-210)],R); line(g,[(x+60,y-240),(x+200,y-240)],WH,12)
def placard(g,x,y):
    line(g,[(x,y-20),(x,y+270)],BR,30); box(g,x-260,y-260,x+260,y+10,WH); txt(g,x,y-175,'PROTEST',80,K); txt(g,x,y-70,'RULES',80,R)
def doc(g,x,y,label='GST'):
    box(g,x-200,y-280,x+200,y+260,WH); txt(g,x,y-180,label,100,K)
    for i in range(5): box(g,x-140,y-70+i*60,x+140,y-45+i*60,GR,10)
    circ(g,x+180,y+180,85,G); txt(g,x+180,y+180,'₹',100)
def fire(g,x,y):
    box(g,x-160,y-260,x+160,y+270,GR,8)
    for r in range(6):
        for c in range(3): box(g,x-120+c*95,y-220+r*78,x-60+c*95,y-175+r*78,K,4)
    for dx,s in ((-60,1),(90,.75)):
        poly(g,[(x+dx,y-200*s),(x+dx+80*s,y-60),(x+dx+50*s,y+10),(x+dx-50*s,y+10),(x+dx-80*s,y-60)],R); poly(g,[(x+dx,y-110*s),(x+dx+35*s,y-30),(x+dx-35*s,y-30)],Y)
def flask(g,x,y):
    box(g,x-50,y-270,x+50,y-80,WH,10); poly(g,[(x-50,y-100),(x+50,y-100),(x+230,y+230),(x-230,y+230)],WH); poly(g,[(x-125,y+40),(x+125,y+40),(x+215,y+215),(x-215,y+215)],B)
    for i in range(10):
        a=i*math.pi/5; circ(g,x+290*math.cos(a),y+270*math.sin(a),16,Y)
def cyber(g,x,y):
    box(g,x-270,y-220,x+270,y+130,GR); box(g,x-240,y-190,x+240,y+100,K,6); poly(g,[(x-340,y+140),(x+340,y+140),(x+300,y+200),(x-300,y+200)],GR)
    g.arc([x-55,y-160,x+55,y-20],180,360,fill=R,width=26); box(g,x-85,y-90,x+85,y+50,R); circ(g,x,y-30,20,K)
def bullet(g,x,y):
    g.pieslice([x-40,y-150,x+340,y+230],270,360,fill=WH); box(g,x-340,y-150,x+155,y+40,WH,10); line(g,[(x-340,y-5),(x+320,y-5)],B,26)
    for i in range(5): box(g,x-300+i*85,y-110,x-240+i*85,y-50,K,10)
    line(g,[(x-340,y+120),(x+340,y+120)],GR,16); txt(g,x,y+200,'350 km/h',70,Y)
def talks(g,x,y,a='IN',b='CN'):
    for dx,c,t in ((-170,Y,a),(170,R,b)):
        circ(g,x+dx,y-140,75,c); box(g,x+dx-110,y-50,x+dx+110,y+110,c,60); txt(g,x+dx,y-140,t,70,K)
    box(g,x-320,y+110,x+320,y+160,BR); line(g,[(x-200,y+160),(x-200,y+270)],BR); line(g,[(x+200,y+160),(x+200,y+270)],BR)
def atom(g,x,y):
    for a in (0,60,120):
        p=[]
        for i in range(73):
            t=i*math.pi/36; u=290*math.cos(t); v=105*math.sin(t); r=math.radians(a); p.append((x+u*math.cos(r)-v*math.sin(r),y+u*math.sin(r)+v*math.cos(r)))
        line(g,p,WH,13)
    circ(g,x,y,70,Y)
def reactor(g,x,y):
    for dx in (-190,30): poly(g,[(x+dx,y+250),(x+dx+40,y-20),(x+dx+25,y-120),(x+dx+155,y-120),(x+dx+140,y-20),(x+dx+180,y+250)],GR); circ(g,x+dx+90,y-170,55,WH); circ(g,x+dx+150,y-220,45,WH)
    atom(g,x+220,y-190) if False else None
def trade(g,x,y):
    for i,c in enumerate((R,Y,G)): box(g,x-270+i*180,y-60,x-110+i*180,y+40,c,6)
    box(g,x-180,y-170,x-20,y-70,B,6); box(g,x,y-170,x+160,y-70,R,6); poly(g,[(x-320,y+50),(x+320,y+50),(x+240,y+160),(x-260,y+160)],GR); waves(g,x,y+190)
    txt(g,x,y-260,'%  ↓',90,Y)
def forest(g,x,y):
    for i,dx in enumerate((-250,-110,30)): poly(g,[(x+dx,y-90-i*20),(x+dx+85,y+160),(x+dx-85,y+160)],G); box(g,x+dx-14,y+160,x+dx+14,y+230,BR,3)
    plane_small=(x+170,y-200); box(g,x+20,y-215,x+320,y-175,WH,20); poly(g,[(x+150,y-200),(x+90,y-300),(x+140,y-300),(x+220,y-200)],GR); poly(g,[(x+150,y-190),(x+90,y-90),(x+140,y-90),(x+220,y-190)],GR)
def fair(g,x,y):
    for i in range(6): poly(g,[(x-300+i*100,y-200),(x-200+i*100,y-200),(x-225+i*100,y-100),(x-275+i*100,y-100)],R if i%2 else WH)
    for dx in (-280,280): line(g,[(x+dx,y-200),(x+dx,y+220)],BR,18)
    box(g,x-300,y+80,x+300,y+220,BR)
    for i in range(11):
        for j in range(2): g.ellipse([x-280+i*52+j*20,y+30+j*28,x-230+i*52+j*20,y+68+j*28],fill=(215,170,110))
def book(g,x,y):
    poly(g,[(x,y-150),(x-300,y-220),(x-300,y+150),(x,y+220)],WH); poly(g,[(x,y-150),(x+300,y-220),(x+300,y+150),(x,y+220)],(225,228,235)); line(g,[(x,y-150),(x,y+220)],GR,10); txt(g,x-150,y-20,'A',190,R); txt(g,x+150,y-20,'B',190,B)
def river(g,x,y):
    for dx in (-190,190):
        line(g,[(x+dx,y-270),(x+dx-50,y-120),(x+dx+40,y+40),(x+dx,y+240)],B,70)
    line(g,[(x-170,y),(x-20,y-50),(x+180,y)],B,38); poly(g,[(x+120,y-55),(x+200,y+5),(x+100,y+40)],WH)
def univ(g,x,y):
    court(g,x,y); box(g,x-40,y+60,x+40,y+180,K,30); txt(g,x,y-170,'U',80,K)
def bridge(g,x,y):
    waves(g,x,y+110); box(g,x-340,y-20,x+340,y+40,GR,8)
    for dx in (-250,0,250): box(g,x+dx-25,y+40,x+dx+25,y+230,WH,4)
    box(g,x-120,y-95,x+40,y-30,R,25); circ(g,x-80,y-25,24,K); circ(g,x,y-25,24,K); line(g,[(x-300,y-20),(x,y-230),(x+300,y-20)],Y,14)
def jet(g,x,y):
    poly(g,[(x+320,y),(x+80,y-45),(x-60,y-250),(x-120,y-250),(x-80,y-45),(x-250,y-40),(x-300,y-120),(x-330,y-120),(x-310,y),(x-330,y+120),(x-300,y+120),(x-250,y+40),(x-80,y+45),(x-120,y+250),(x-60,y+250),(x+80,y+45)],GR); circ(g,x+150,y,28,B)
def police(g,x,y):
    for o in (-60,100):
        box(g,x-320,y+o,x+320,y+o+80,Y,8)
        for i in range(6): poly(g,[(x-300+i*110,y+o+80),(x-250+i*110,y+o),(x-200+i*110,y+o),(x-250+i*110,y+o+80)],K)
    for dx in (-270,270): line(g,[(x+dx,y+100),(x+dx,y+250)],GR)
    txt(g,x,y-170,'POLICE SOP',72)
def rate(g,x,y):
    for i,h in enumerate((120,200,300,420)): box(g,x-290+i*140,y+240-h,x-200+i*140,y+240,G if i<3 else R,10)
    line(g,[(x-260,y),(x+90,y-270)],Y,26); poly(g,[(x+60,y-300),(x+180,y-310),(x+140,y-200)],Y); txt(g,x-200,y-200,'₹',150)
def jobs(g,x,y):
    circ(g,x+210,y-190,75,Y); box(g,x-340,y+80,x+340,y+250,BR,30)
    for i in range(6): line(g,[(x-310+i*120,y+110),(x-270+i*120,y+230)],K,8)
    line(g,[(x-120,y-230),(x-40,y+80)],WH,28); poly(g,[(x-80,y+50),(x+10,y+30),(x+30,y+160),(x-50,y+180)],GR)
def tunnel(g,x,y):
    poly(g,[(x-340,y+230),(x-90,y-270),(x+60,y-20),(x+160,y-160),(x+340,y+230)],GR); poly(g,[(x-145,y-160),(x-90,y-270),(x-25,y-160),(x-90,y-190)],WH)
    g.pieslice([x-130,y+60,x+130,y+400],180,360,fill=K); box(g,x+180,y-300,x+270,y-150,R,20); line(g,[(x+225,y-300),(x+260,y-350)],WH,10); txt(g,x+225,y-225,'HAM',34)
def derail(g,x,y):
    line(g,[(x-340,y+170),(x+340,y+170)],GR,18)
    for i in range(10): line(g,[(x-320+i*70,y+170),(x-340+i*70,y+220)],BR,16)
    box(g,x-330,y-40,x-60,y+130,B,20)
    poly(g,[(x-20,y-30),(x+250,y-130),(x+310,y+50),(x+40,y+150)],R)
    for i in range(3): box(g,x-300+i*80,y,x-250+i*80,y+55,WH,8)
    poly(g,[(x+200,y-290),(x+290,y-150),(x+110,y-150)],Y); txt(g,x+200,y-190,'!',70,K)
def sewer(g,x,y):
    g.ellipse([x-260,y+40,x+260,y+240],fill=GR); g.ellipse([x-200,y+75,x+200,y+205],fill=K); line(g,[(x-60,y-80),(x-60,y+160)],Y,18); line(g,[(x+60,y-80),(x+60,y+160)],Y,18)
    for i in range(5): line(g,[(x-60,y-50+i*48),(x+60,y-50+i*48)],Y,14)
    g.pieslice([x-110,y-290,x+110,y-90],180,360,fill=Y); box(g,x-135,y-195,x+135,y-170,Y,8)
def phone(g,x,y,label='SPAM'):
    box(g,x-170,y-290,x+170,y+290,WH,45); box(g,x-145,y-240,x+145,y+230,K,14); txt(g,x,y-130,label,70,Y); circ(g,x,y+60,90,R); line(g,[(x-55,y+115),(x+55,y+5)],WH,24)
def social(g,x,y):
    phone(g,x-90,y,'APPS'); poly(g,[(x+60,y-80),(x+290,y-80),(x+260,y+140),(x+175,y+240),(x+90,y+140)],G); line(g,[(x+115,y+50),(x+160,y+100),(x+240,y-10)],WH,26)
def sim(g,x,y):
    poly(g,[(x-260,y-230),(x-20,y-230),(x+60,y-150),(x+60,y+170),(x-260,y+170)],WH); box(g,x-205,y-80,x+5,y+90,Y,20); line(g,[(x-100,y-80),(x-100,y+90)],BR,10); line(g,[(x-205,y+5),(x+5,y+5)],BR,10)
    line(g,[(x+60,y+10),(x+150,y+10)],WH,16); chat(g,x-20,y+200)
def aichip(g,x,y,label='AI'):
    for i in range(5):
        o=-130+i*65; line(g,[(x-290,y+o),(x+290,y+o)],GR,16); line(g,[(x+o,y-290),(x+o,y+290)],GR,16)
    box(g,x-190,y-190,x+190,y+190,B,30); txt(g,x,y,label,150)
def weather(g,x,y):
    circ(g,x+150,y-150,90,Y)
    for dx,dy,r in ((-150,0,100),(-20,-60,130),(120,10,95)): circ(g,x+dx,y+dy,r,WH)
    box(g,x-150,y,x+130,y+105,WH,40); line(g,[(x-100,y+270),(x-100,y+150)],GR,20); g.arc([x-175,y+120,x-25,y+200],180,360,fill=Y,width=22)
    for i in range(3): line(g,[(x+i*80,y+140),(x-30+i*80,y+230)],B,18)
def sugar(g,x,y):
    for bx,by in ((-200,80),(-30,80),(140,80),(-115,-90),(55,-90),(-30,-260)):
        box(g,x+bx,y+by,x+bx+150,y+by+150,WH,14); line(g,[(x+bx+20,y+by+30),(x+bx+110,y+by+30)],GR,7)
    txt(g,x+260,y-190,'₹60',80,Y)
def pots(g,x,y):
    box(g,x-340,y+170,x+340,y+260,BR)
    for dx,s in ((-200,1),(30,1.3),(230,.8)):
        g.ellipse([x+dx-90*s,y+170-190*s,x+dx+90*s,y+185],fill=(190,100,60)); box(g,x+dx-45*s,y+140-200*s,x+dx+45*s,y+180-190*s,(150,75,45),8)
    txt(g,x,y-230,'3000 YRS',75,Y)
def statue(g,x,y):
    box(g,x-170,y+180,x+170,y+260,GR); poly(g,[(x-90,y+180),(x-55,y-60),(x+55,y-60),(x+90,y+180)],BR); circ(g,x,y-130,65,BR); poly(g,[(x-35,y-185),(x,y-270),(x+35,y-185)],BR)
    g.ellipse([x+60,y-190,x+260,y+10],outline=WH,width=26); line(g,[(x+230,y-20),(x+310,y+70)],WH,30); txt(g,x+160,y-90,'?',100,Y)
def car(g,x,y):
    poly(g,[(x-180,y-40),(x-100,y-180),(x+120,y-180),(x+230,y-40)],B); box(g,x-320,y-50,x+320,y+100,B,50); box(g,x-85,y-150,x+5,y-55,WH,8); box(g,x+30,y-150,x+110,y-55,WH,8)
    for dx in (-190,190): circ(g,x+dx,y+105,75,K); circ(g,x+dx,y+105,32,GR)
    txt(g,x,y-270,'FOR SALE',70,Y)
def calendar(g,x,y):
    box(g,x-240,y-230,x+240,y+250,WH); box(g,x-240,y-230,x+240,y-120,R); txt(g,x,y-175,'VB-G RAM G',52); txt(g,x,y+30,'+50',190,G); txt(g,x,y+170,'WORK DAYS',56,K)
def elephant(g,x,y):
    g.ellipse([x-220,y-130,x+200,y+140],fill=GR); circ(g,x+180,y-70,125,GR); g.ellipse([x+60,y-170,x+190,y+30],fill=(120,128,145))
    for dx in (-170,-60,60,140): box(g,x+dx-35,y+70,x+dx+35,y+260,GR,20)
    line(g,[(x+270,y-40),(x+320,y+80),(x+300,y+200),(x+340,y+220)],GR,52); circ(g,x+230,y-100,14,K); line(g,[(x+240,y),(x+300,y+50)],WH,18); line(g,[(x-215,y-40),(x-270,y+80)],GR,14)
def glove(g,x,y):
    circ(g,x-20,y-80,190,R); box(g,x-190,y-80,x+150,y+130,R,70); circ(g,x+165,y+10,80,R); box(g,x-160,y+120,x+120,y+250,WH,24); txt(g,x-20,y+185,'54 kg',60,K)
def doping(g,x,y):
    box(g,x-250,y-70,x+120,y+60,WH,20); box(g,x-150,y-55,x+100,y+45,B,8); line(g,[(x+120,y-5),(x+310,y-5)],GR,14); line(g,[(x-250,y-5),(x-330,y-5)],GR,30); line(g,[(x-330,y-70),(x-330,y+60)],GR,30)
    g.ellipse([x-200,y-300,x+200,y+300],outline=R,width=34); line(g,[(x-140,y-210),(x+140,y+210)],R,34)
def village(g,x,y):
    for i,dx in enumerate((-220,40)):
        box(g,x+dx-100,y+30,x+dx+100,y+220,BR,8); poly(g,[(x+dx-140,y+45),(x+dx,y-110),(x+dx+140,y+45)],Y); box(g,x+dx-30,y+120,x+dx+30,y+220,K,6)
    circ(g,x+245,y-80,100,G); box(g,x+230,y,x+260,y+220,BR,4); txt(g,x-60,y-230,'GRAM SABHA',62,Y)
def hillrail(g,x,y):
    poly(g,[(x-340,y+80),(x-120,y-270),(x+40,y-70),(x+170,y-220),(x+340,y+80)],GR); poly(g,[(x-177,y-180),(x-120,y-270),(x-49,y-181),(x-115,y-205)],WH)
    box(g,x-260,y+80,x+200,y+200,R,30)
    for i in range(4): box(g,x-230+i*105,y+105,x-155+i*105,y+150,WH,8)
    line(g,[(x-340,y+240),(x+340,y+240)],WH,14)
def doc_news(g,x,y): doc(g,x,y,'NEWS')
ICONS={k:v for k,v in globals().items() if callable(v)}
def make(path,icon,head,bg):
    im=Image.new('RGB',(W,H),bg); g=ImageDraw.Draw(im)
    dk=tuple(int(c*.72) for c in bg); g.ellipse([760,-120,1760,1020],fill=dk); box(g,80,110,230,126,Y,6)
    ICONS[icon](g,1180,450)
    lines=head.split('|'); n=104
    while max(F(n).getlength(l) for l in lines)>690: n-=4
    for i,l in enumerate(lines): g.text((80,450+(i-(len(lines)-1)/2)*n*1.3),l,font=F(n),fill=WH,anchor='lm')
    g.text((80,815),'JANPATH',font=F(44),fill=Y,anchor='lm')
    im.save(path,quality=86,optimize=True)
