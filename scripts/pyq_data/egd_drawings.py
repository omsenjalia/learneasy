"""Solution drawings for the EGD curve questions (dimensions in mm)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def line(a,*pts,s='k-',w=1.0):
    x,y=zip(*pts); a.plot(x,y,s,lw=w)
def at(c,r,deg):
    t=np.radians(deg); return (c[0]+r*np.cos(t),c[1]+r*np.sin(t))
def arc(a,c,r,t0,t1,s='b-',w=1.8):
    line(a,*[at(c,r,t) for t in np.linspace(t0,t1,60)],s=s,w=w)
def name(a,p,t): a.annotate(t,p,xytext=(3,3),textcoords='offset points',fontsize=9)
def ray(a,c,r,deg): line(a,c,at(c,r,deg),s='k--',w=.6)

def ellipse(a,A,B,foci=True):
    t=np.linspace(0,2*np.pi,200)
    a.plot(A*np.cos(t),B*np.sin(t),'b',lw=1.8)
    line(a,(-A,0),(A,0),s='k-.',w=.6); line(a,(0,-B),(0,B),s='k-.',w=.6)

def s25_1b(a):
    b=np.sqrt(70**2-50**2); ellipse(a,70,b)
    for x,t in ((-50,'A'),(50,'B')): a.plot(x,0,'ko',ms=3); name(a,(x,0),t)
    P=(0,b); name(a,P,'P'); line(a,(-50,0),P,(50,0),s='k--',w=.6)
    line(a,(-45,b),(45,b),s='r-'); line(a,(0,b+22),(0,b-25),s='g-')
    name(a,(45,b),'tangent'); name(a,(0,b+18),'normal')

def s25_1c(a):
    V=[np.array((0.,0)),np.array((25.,0))]
    for i in range(1,5): V.append(V[-1]+25*np.array(at((0,0),1,60*i)))
    line(a,*V,V[0],w=1.5)
    for p,t in zip(V,'ABCDEF'): name(a,p,t)
    for i,r in enumerate((105,80,55,30,5)): arc(a,V[i+1],r,60*i,60*i+60)
    for i,r in enumerate((40,15)): arc(a,V[i+1],r,60*i,60*i+60,'r-')
    line(a,V[1],(130,0),s='k--',w=.6); name(a,(130,0),'G'); name(a,(65,0),'M')

def swing(a,angles,radii,L):
    for t in sorted(set(angles)): ray(a,(0,0),L,t)
    P=[at((0,0),r,t) for t,r in zip(angles,radii)]
    line(a,*P,s='b.-',w=1.6); name(a,(0,0),'O'); name(a,P[0],'start'); name(a,P[-1],'end')

def s25_1cor(a):
    i=np.linspace(0,12,121)
    swing(a,[90+15*round(k) for k in range(7)]+[90+15*(12-k) for k in range(7,13)],[10+7.5*k for k in range(13)],100)

def s26_1c(a):
    R=20*np.pi; arc(a,(0,0),R,0,180); line(a,(-R,0),(R,0),w=1.5)
    for t in range(0,181,30): ray(a,(0,0),R,t); name(a,at((0,0),R,t),f'{t}°')

def s26_2a(a):
    V=[np.array((0.,0))]
    for i in range(8): V.append(V[-1]+40*np.array(at((0,0),1,45*i)))
    line(a,*V,w=1.5)
    for i in range(1,9): arc(a,V[i%8],40*i,45*(i-1)-180,45*i-180)

def s26_2b(a):
    ellipse(a,50,np.sqrt(50**2-(100/3)**2))
    for x in (-100/3,100/3): a.plot(x,0,'ko',ms=3); name(a,(x,0),'F')
    for x in (-75,75): line(a,(x,-45),(x,45)); name(a,(x,45),'directrix')
    t=np.linspace(-np.pi/2,np.pi/2,100)
    for r in (50,np.sqrt(50**2-(100/3)**2)): a.plot(r*np.cos(t),r*np.sin(t),'k:',lw=.8)

def s26_2c(a):
    for t in range(0,360,30): ray(a,(0,0),75,t)
    t=np.linspace(0,360,361)
    line(a,*[at((0,0),15+d/6,d) for d in t],s='b-',w=1.8)
    for d in range(0,361,30): a.plot(*at((0,0),15+d/6,d),'ko',ms=3)
    name(a,(0,0),'O')

def s26_2cor(a):
    pos=[0,1,2,3,4,3,2,1,0,-1,-2,-3,-4,-3,-2,-1,0]   # steps of 10 degrees, + is right
    swing(a,[90-10*k for k in pos],[22+8*i for i in range(17)],150)

DRAWINGS={('S25','1b'):s25_1b,('S25','1c'):s25_1c,('S25','1cOR'):s25_1cor,('S26','1c'):s26_1c,
          ('S26','2a'):s26_2a,('S26','2b'):s26_2b,('S26','2c'):s26_2c,('S26','2cOR'):s26_2cor}

def draw(key,path):
    fig,a=plt.subplots(figsize=(5,5)); DRAWINGS[key](a)
    a.set_aspect('equal'); a.axis('off')
    fig.savefig(path,dpi=130,bbox_inches='tight'); plt.close(fig)
