# Radial train. Each eye sits on a bowed quill above two swept fields of barbs.
group('02   /   Peacock • train')
jade=palette('Malachite','006b58 00866c 14856b 379451 276342 005e56',.45,.4,.065,0,330)
fern=palette('Verdigris','0c443b 0f5341 1b6452 154e44 1c6242 115448',.34,.47,.045)
tips=palette('Barbules','60ad58 9fba46 00bc97 3cbd86 45a576 b1bf52 198e65 51b864',.52,.36,.11)
bronze=palette('Rachis','ba8030 d5aa50 9c712e',.65,.37,.08)
eyes=palette('Eyespot','124330 879927 e9a124 b86710 005548 00c8aa 0087e5 021987 06082b',.34,.42,.095,74,310,.065)
navy=mat('Lapis','061e57',.28,.39,.065,125)
blue=palette('Kingfisher','013dc3 0146cc 0345a4 005ae6 0645ac 0257cb',.4,.35,.16,0,380,.18)
aqua=mat('Enamel • aqua','07b9d4',.38,.28,.21,0,390,.3)
base=V((0,.42,1.10))
fan=rig('Train • breath',base)
for sec,angle in [(0,-.025),(5,.024),(12,-.025),(17,.02),(21,-.053),(24,.015),(27,-.02),(32,-.025)]:
    key(fan,'rotation_euler',sec,(angle,-angle*.25,angle*.35))
def quill(theta,lenz,level):
    u=V((.84*sin(theta),0,cos(theta)))
    v=V((cos(theta),0,-.84*sin(theta))).normalized()
    fudge=R(-.035,.035)
    def at(s):
        return base+u*s+v*(fudge*s*s*.3)+Y*(.34*(s/3.5)**2-level*.087-.09*s*sin(theta)**2)
    width=.193*(1-level*.054)
    shade=pick(fern)
    # concave vanes with ribbed edges
    for h in [-1,1]:
        count=26
        rows=[]
        for i in range(count+1):
            k=i/count
            s=k*lenz
            wd=width*(.4+.63*sin(pi*k*.86)**.8)
            rows.append([at(s)+v*(h*j*wd)+u*(j*.15)+Y*(.05*j*j) for j in (0,.45,.87)])
        rings(rows,shade,False,False)
        N=int(81*lenz)
        for j in range(N):
            s=(j+rand()*.42)*lenz/N
            k=s/lenz
            length=R(.86,1.24)
            wd=width*(.42+.65*sin(pi*k*.83)**.83)*length
            reach=R(.22,.34)*length*(1-.33*level/5)
            line=pick(jade+tips if rand()>.58 else jade+fern)
            bias=R(-.012,-.003)
            tt=[0,.3,.61,.83,1]
            pts=[at(s+t*reach)+v*(h*wd*(1-(1-t)**1.6))+Y*(bias+.037*t*t)+u*(.04*t*t*t) for t in tt]
            radius=R(.003,.010)
            ribbon(pts,[(u*(1-t*.7)-v*h*t)*radius*(1-t**3) for t in tt],line)
        for j in range(8):
            s=lenz-R(.012,.112)
            tube([at(s)+v*h*.03,at(s+.17)+v*h*width,at(s+.32)+v*h*R(.12,.21),at(s+R(.36,.49))+v*h*R(.04,.18)],[.003,.0033,.002,.0002],pick(tips+bronze),4,3)
    tube([at(lenz*j/14)-.019*Y for j in range(15)],[.013-.008*j/14 for j in range(15)],pick(bronze),7)
    # Raised, asymmetric concentric eye, open notch at the base
    b=at(lenz+.092)-Y*.058
    g=(1-level*.059)*R(.72,.88)
    if abs(theta)<.23 and .96<lenz<1.88:return
    for h in [-1,1]:
        for j in range(29):
            f=j/29
            s=lenz-.18+.29*f
            reach=R(.34,.52)-.2*f
            ts=[0,.22,.44,.68,.86,1]
            pts=[at(s+reach*t)+v*(h*width*(.5+f*.31+R(-.01,.01)+.55*sin(t*2.68)-t*t*f*.68))-Y*(.025+.013*f) for t in ts]
            ribbon(pts,[v*(.0048*(1-t**3)) for t in ts],pick(tips+jade))
    for i,(a,c,shift) in enumerate([(.184,.31,.01),(.165,.26,.012),(.147,.231,.011),(.134,.216,.008),(.117,.184,-.004),(.107,.163,-.014),(.092,.144,-.024),(.077,.119,-.025),(.066,.099,-.026)]):
        rings_eye=[]
        for f in (1,.81,.48,.001):
            row=[]
            for j in range(64):
                phi=j*2*pi/64
                x,z=cos(phi),sin(phi)
                notch=exp(-x*x*19)*max(0,-z)**2 if i>=7 else 0
                row.append(b+g*(v*(x*a*f*(1+.20*z))+u*(shift+(z+.53*notch)*c*f))+Y*(.009*f*f-.0036*i))
            rings_eye.append(row)
        rings(rings_eye,eyes[i],True,False)
    for j in range(49):
        phi=2*pi*(j+.3)/49
        x,z=cos(phi),sin(phi)
        if z<-.96:continue
        q=b+g*(v*(x*.155*(1+.2*z))+u*(.012+z*.237))
        ribbon([q-Y*.001,q+g*(v*x*.017+u*.033),q+g*(v*x*.024+u*.071)],[v*.0017,v*.0013,v*.0003],pick(tips+[bright]))
for level,(number,length,spread) in enumerate([(32,3.05,88),(28,2.63,87),(24,2.22,86),(20,1.84,86),(16,1.47,87),(12,1.13,86),(9,.82,82)]):
    for k in range(number):
        theta=radians(spread*((k+.5*(level%2))/(number-1+(level%2))*2-1)+R(-.76,.76))
        quill(theta,length*(1-.047*sin(theta)**4)+R(-.073,.073),level)
    finish('Ocelli • tier %02d • %d feathers'%(level+1,number),fan,origin=base)
group('03   /   Peacock • mantle & crown')
# Legs, scutes and toes
leg=mat('Burnished feet','996239',.36,.48)
for h in [-1,1]:
    x=h*.132
    yy=-.45+h*.038
    tube([(x,yy,.47),(x*.96,yy+.09,.70),(x*.94,yy+.02,.81),(x*.94,yy,.99)],[.035,.029,.047,.071],leg,12,4)
    for j in range(11):
        ball((x,yy+.008*j,.497+.019*j),(.032,.034,.006),pick(bronze),10)
    for a in (-.82,0,.82,3.14):
        d=V((sin(a+h*.17),-cos(a+h*.17),0))*(.235 if not a else .149)
        o=V((x,yy,.48))
        tube([o,o+d*.4+Z*.003,o+d*.84-Z*.016,o+d-Z*.025],[.024,.017,.011,.001],leg,8,4)
finish('Tarsi • ringed')
# Neck and breast contour
contour=[(0,-.26,.77,.01,.01),(0,-.27,.83,.204,.23),(0,-.29,1.02,.34,.374),(0,-.30,1.23,.377,.412),(0,-.345,1.43,.285,.338),(.012,-.405,1.58,.178,.216),(.032,-.449,1.8,.128,.149),(.063,-.47,2.04,.107,.117),(.102,-.506,2.20,.094,.109),(.136,-.54,2.335,.116,.126),(.15,-.54,2.39,.109,.113)]
profile(contour,navy,64,6)
samples=smooth(contour,10)
def neck(z):
    for a,b in zip(samples,samples[1:]):
        if a[2]<=z<=b[2]:return a+(b-a)*((z-a[2])/(b[2]-a[2]))
    return samples[-1]
# Overlapping, fluted scale feathers on the breast
for i in range(41):
    z=.855+i*.036
    x,y,_,r,d=neck(z)
    num=int(19+r*27)
    for j in range(num):
        a=2*pi*(j+.5*(i%2))/num
        if sin(a)>.6:continue
        normal=V((cos(a),sin(a),0))
        u=V((-sin(a),cos(a),0))
        col=pick(blue if i>6 else blue[:3]+[navy])
        if cos(a)>.79 and rand()<.4:col=pick([aqua,blue[3]])
        rows=[]
        for jz,wd in [(0,.04),(.2,.72),(.4,1),(.65,.97),(1,.48)]:
            tx,ty,zz,rx,ry=neck(z+.086*jz)
            o=V((tx+rx*cos(a),ty+ry*sin(a),zz))+normal*(.006+.017*(1-jz))
            rows.append([o+u*(w*wd*pi*(r+.019)/num*1.32)+normal*(.006*(1-abs(w))*wd) for w in (-1,-.5,0,.5,1)])
        rings(rows,lambda k,l: (blue[3] if k==1 and rand()<.6 else col),False,False)
finish('Breast • scalloped lapis')
for h in [-1,1]:
    ball((h*.298,-.138,1.218),(.171,.404,.349),fern[0],32,(.45,h*.1,h*.23))
    for i in range(11):
        for j in range(8):
            a=-1.53+.325*(j+.5*(i%2))
            z=1.012+i*.054
            f=sqrt(max(.025,1-((z-1.261)/.356)**2))
            o=V((h*(.282+.173*cos(a)*f),-.154+sin(a)*.408*f+.19*(z-1.22),z))
            side=V((-sin(a)*h,cos(a)*1.4,0)).normalized()
            norm=V((h*cos(a),sin(a),0))
            leaf(o+Z*.075,-Z*.153+norm*.024,side,.066,norm*.023,pick(jade+tips if i>=6 else fern+jade),gold,8,.25,.58)
finish('Shoulders • green coverts')
pivot=V((.13,-.536,2.306))
head=rig('Head • gaze',pivot)
for t,a,b,c in [(0,-.04,-.03,-.21),(4,.04,.08,.12),(6,.03,-.04,.07),(10,-.05,-.06,-.25),(17,-.03,.1,-.28),(22,-.06,.07,-.1),(23,0,-.06,.13),(25,.05,-.08,.17),(27,-.02,.07,-.2),(30,-.02,.02,-.24),(32,-.04,-.03,-.21)]:
    key(head,'rotation_euler',t,(a,b,c))
def headpart(n):finish(n,head,origin=pivot)
ball((.159,-.55,2.388),(.192,.15,.158),blue[1],48,(0,.11,0))
ball((.226,-.575,2.374),(.138,.14,.097),navy,36)
beak=mat('Horn','dda259',.22,.33,0,48)
profile([(.29,-.567,2.361,.072,.053),(.36,-.57,2.354,.062,.042),(.44,-.573,2.32,.032,.023),(.48,-.576,2.282,.001,.002)],beak,24,5,'x')
profile([(.29,-.567,2.319,.066,.022),(.359,-.57,2.311,.048,.018),(.464,-.576,2.287,.001,.002)],bronze[0],24,4,'x')
for h in (-1,1):
    def point(x,y,z):return V((x,-.55+h*y,z))
    tube([point(.312,.086,2.331),point(.363,.077,2.322),point(.415,.061,2.307),point(.473,.03,2.285)],[.005,.005,.003,.0005],black,7,4)
    ball(point(.36,.082,2.366),(.018,.008,.006),black,16,(0,.33,0))
    for dz,thick in [(1,.021),(-1,.024)]:
        tube([point(.058,.098,2.392+dz*.054),point(.125,.124,2.402+dz*.064),point(.202,.14,2.406+dz*.06),point(.262,.131,2.408+dz*.041),point(.31,.105,2.394+dz*.016)],[.002,thick,.021,.013,.001],bone,12,5)
    for radius,dep,col in [(.053,.145,black),(.041,.154,gold),(.035,.159,amber),(.027,.17,ink)]:
        ball(point(.221,dep,2.406),(radius,radius*.42,radius*.95),col,26)
    ball(point(.232,.182,2.42),.007,catch,12)
    ball(point(.214,.182,2.397),.0034,catch,10)
headpart('Face • kohl, ivory & horn')
for i in range(17):
    f=i/16
    a=-.95+.99*f
    v=V((sin(a),R(-.23,.23),cos(a)))
    side=V((cos(a),0,-sin(a)))
    b=V((.112,-.548,2.485))
    p=b+v*R(.235,.299)
    tube([b,b+v*.13+X*.014,p],[.005,.003,.004],bronze[0],6,4)
    leaf(p,v*.098,side,.031,Y*.008,pick(blue+jade),aqua,9,.31,.59)
    ball(p+v*.069-Y*.008,(.022,.009,.03),aqua,12,(0,a,0))
headpart('Crest • seventeen standards')
