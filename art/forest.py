# Framing branches, golden shower blossoms and soft specks of pollen
group('09   /   Overhanging boughs')
bark=mat('Teak','352522',.05,.66,0,21)
canopy=palette('Canopy','0a2720 143323 0f4028 284725 52621f 687322 26491f 29371e',.07,.58,.04,18)
cassia=palette('Amaltas','ffad0a ffca16 f88e08 ffdd32 ffd357',.16,.45,.18)
def garland(p,L):
    d=V((R(-.105,.092),R(-.15,.15),-1))
    tube([p,p+d*.35*L,p+d*L],[.007,.004,.001],canopy[4],5,3)
    for i in range(22):
        k=i/22
        a=i*2.4
        v=V((cos(a),sin(a),-.39))
        q=p+d*L*k
        end=q+v*L*(1-k*.65)*R(.063,.18)
        tube([q,end],[.0024,.001],canopy[4],4)
        s=R(.022,.049)*(.99-k*.46)
        if k>.82:ball(end,s,pick(cassia),6)
        else:
            for j in range(5):
                u=V((sin(j*1.257),cos(j*1.257),R(-.5,.13)))
                leaf(end,u*s*1.4,u.cross(Z),.62*s,-Z*s*.19,pick(cassia),detail=4,power=.5)
def twig(p,d,scale,sprig=True):
    end=p+d
    tube([p,p+d*.52+Z*.06,end],[.019*scale,.011*scale,.001],bark,6,4)
    for i in range(11):
        a=i*2.4;f=(i+1)/11
        q=p+d*f+Z*.06*sin(pi*f)
        v=V((sin(a),cos(a),R(-1.39,.22)))
        dr=(v+d.normalized()*.63)*R(.136,.39)*scale
        leaf(q,dr,(cos(a),-sin(a),.2),R(.023,.076)*scale,Z*.071*scale,pick(canopy),canopy[4] if rand()<.33 else None,detail=7,flute=.26)
    if sprig:garland(end,R(.27,.82)*scale)
for h in (-1,1):
    for k in range(3):
        o=V((h*6.61,2.86+k*.67,4.84+k*.19))
        e=V((h*(2.74+k*.52),2.45+k*.46,5.01-k*.345))
        d=e-o
        tube([o,o+d*.41+Z*.22,o+d*.71+Z*.05,e],[.283,.186,.077,.022],bark,12,6)
        for i in range(24):
            t=R(.09,1)
            p=o+d*t+Z*.17*sin(pi*t)
            v=V((-h*R(.06,.58),R(-.56,.25),R(-.56,.61)))
            twig(p,v,R(.68,1.34),rand()<.13 and t>.34)
    for j in range(4):
        x=h*(8.43+j*.86)
        y=9.1+j*.62
        tube([(x,y,0),(x-h*.13,y-.18,2.47),(x+h*.45,y-.41,5.8)],[.47,.286,.175],bark,12,5)
        for i in range(9):
            a=R(0,6.28)
            o=V((x,y,2.5))
            d=V((1.79*sin(a),1.97*cos(a),R(1.2,3.4)))
            tube([o,o+d*.52,d+o],[.166,.077,.023],bark,7,4)
            for j in range(6):
                twig(d+o,V((R(-.88,.88),R(-.62,.62),R(-.4,.8))),1.87,False)
for p in [(-4.25,1.88,4.51),(-4.56,1.95,4.42),(3.79,2.52,4.57),(4.33,2.41,4.72),(4.54,2.22,4.41)]:
    garland(V(p),R(.43,.95))
finish('Cassia • blossom clusters')
group('10   /   Gnats')
pollen=glow('Gnats in backlight','ffdfaf',1.39)
for i in range(6):
    for j in range(19):
        x=R(-6.1,6.1);y=R(-1.4,6)
        if abs(x)<1.3 and y<1:continue
        ball((x,y,R(.33,4.61)),R(.0005,.0029),pollen,7)
    drift=finish('Drift %02d'%i)
    for k in range(10):
        key(drift,'location',k*4,(.2*sin(k+i),.15*cos(k+i),.13*k+.08*sin(2*k+i)))
