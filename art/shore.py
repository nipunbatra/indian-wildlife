"""Wet soil, sediment shelves and patches of grass around each animal."""
group('08b  /   Mudbanks and sedges')
random.seed(523)
silt=palette('Silt','4f4539 454233 746147 615343 312f24',.04,.56,.002,44)
grass=palette('Sedge','344526 5a5f2a 726729 5d6539 354426 6d612e 98814c 867c41 4c5830',0,.65,.009)
for h in (-1,1):
    for i in range(2650):
        x=R(3.24,8.7)*h
        y=R(4.68,8.54) if h==1 else R(5.32,9.1)
        if h>0 and ((x-6)/2.88)**2+((y-6.6)/1.96)**2>.974:continue
        if h<0 and ((x+7.8)/2.78)**2+((y-7.9)/2.4)**2>.96:continue
        clump=noise.noise(V((x*2.78,y*2.21,.31)))
        base=V((x,y,.058))
        if clump<-.15 and rand()<.34:
            r=R(.011,.063)
            ball(base,(r,r*.72,r*.58),pick(silt),7,rough=.24)
        if clump<-.04 and rand()<.7:continue
        for k in range(11):
            a=R(0,2*pi)
            d=V((cos(a),sin(a),0))
            o=base+d*R(.009,.053)
            blade=R(.034,.131)*(.64+max(-.34,clump)*2)
            tip=o+(Z+R(.38,1.12)*d)*blade
            axis=d.cross(Z)*R(.0018,.005)
            ribbon([o,o.lerp(tip,.56)+Z*blade*.19,tip],[axis,axis*.62,axis*.031],pick(grass))
    finish('Bank • clumps of sedge')
for i in range(418):
    pos=V((R(-1.21,1.23),R(-1.19,.387),.432))
    if (pos.x/1.154)**2+((pos.y+.35)/.77)**2>.84:continue
    if (abs(pos.x)<.28 and -.75<pos.y<-.21):continue
    s=R(.006,.032)
    ball(pos,(s,.86*s,.568*s),pick(silt),7,rough=.32)
finish('Grit and scree')
# Radial waves grow and flatten, reflecting skylight as the tips leave the pond.
for x,y,t in [(-5.16,5.78,5.03),(-4.346,6.41,4.64),(-4.32,6.44,5.74),(-4.821,5.72,6.31),(-4.81,5.72,7.44),(-4.81,5.72,7.74),(-4.82,5.69,21.88),(-4.36,6.42,28.43)]:
    for j in range(3):
        points=[]
        for k in range(112):
            a=2*pi*k/112
            v=V((cos(a),sin(a),0))
            r=1+.008*sin(7*a+j)+.013*cos(5*a)
            points.append([v*(r+d)+Z*z for d,z in [(-.054,-.002),(-.031,.0025),(0,.0048),(.047,.001),(.086,-.001)]])
        rings(points,water,True,False)
        wave=finish('Trunk • pressure wave')
        wave.location=(x,y,0)
        for dt,r,h in [(-.06,.02,0),(0,.09,.25),(.29,.341,.78),(.67,.56,.36),(1.47,.942,0)]:
            key(wave,'scale',t+dt+j*.16,(r if h else 0,r if h else 0,h))
