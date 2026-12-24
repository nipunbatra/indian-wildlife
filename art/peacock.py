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
random.seed(189)
scale=palette('Scutes','514638 716354 615749 51483c',0,.69,0,93)
for h in (-1,1):
    x=h*.128
    y=-.43+h*.061
    tube([(x,y,.476),(x*.96,y+.128,.782),(x*.94,y+.076,.846),(x*.94,y,.99)],[.024,.019,.032,.067],scale[1],12,4)
    for j in range(18):
        ball((x,y+.0069*j-.009,.499+.0159*j),(.019,.015,.0085),pick(scale),12,(-.355,0,0))
    for a in (-.75,0,.76,3.14):
        d=V((sin(a+h*.18),-cos(a+h*.18),0))*(.235 if not a else .149)
        o=V((x,y,.482))
        tube([o,o+d*.4+Z*.003,o+d*.84-Z*.013,o+d-Z*.021],[.018,.014,.009,.006],scale[1],9,4)
        tube([o+d*.94-Z*.017,o+d*1.06-Z*.018,o+d*1.145-Z*.03],[.009,.006,.0001],scale[0],7,4)
        for j in range(8):
            t=j*.103+.103
            ball(o+d*t+Z*(.006-.015*t*t),(.013-t*.005,.01,.008),pick(scale),8)
    q=V((x,y+.039,.571))
    tube([q,q+Y*.039,q+Y*.065+Z*.026],[.012,.009,.0002],scale[0],9,4)
finish('Tarsi • claws & spurs')

# The outer contour is sampled again at each row of pennaceous feathers.
indigo=palette('Throat','011334 051b39 082154 031a36 061f39 09274b',.14,.52,.022,150)
breast=palette('Iridescent breast','003591 062c78 014c9c 003f95 023886 083889 0058a0 004b99',.31,.39,.078,180,325)
flank=palette('Neck • edge','005989 00729f 004997 007b9b 006ba0',.3,.43,.06,130,380)
coverts=palette('Mantle','123b32 067161 155c46 274931 218464 1e653d 7b8639',.25,.43,.04,100)
barring=palette('Barred scapulars','262526 3a2e24 66492a 85673d b8a071 d0b288',.05,.62,.01,92)
contour=[(0,-.17,.771,.01,.01),(0,-.18,.823,.188,.244),(0,-.21,1.017,.328,.424),(-.02,-.237,1.229,.343,.426),(-.04,-.307,1.422,.246,.307),(-.054,-.404,1.602,.16,.199),(-.04,-.468,1.804,.116,.141),(.013,-.508,2.024,.091,.105),(.069,-.535,2.2,.076,.091),(.097,-.542,2.322,.085,.092),(.116,-.55,2.367,.071,.082),(.148,-.55,2.4,.01,.01)]
profile(contour,indigo[0],64,6)
samples=smooth(contour,10)
def neck(z):
    for a,b in zip(samples,samples[1:]):
        if a[2]<=z<=b[2]:return a+(b-a)*((z-a[2])/(b[2]-a[2]))
    return samples[-1]
for i in range(74):
    z=.806+i*.0207
    x,y,_,r,d=neck(z)
    num=int(23+r*66)
    for j in range(num):
        a=2*pi*(j+.5*(i%2)+R(-.22,.22))/num
        if sin(a)>.71:continue
        n=V((cos(a),sin(a),0))
        u=V((-sin(a),cos(a),0))
        color=indigo if z<R(.995,1.205) else (flank if abs(cos(a))>R(.77,1) and z>1.37 else breast)
        col=pick(color); width=pi*(r+.011)/num*R(1.12,1.58)
        rows=[];rise=R(.039,.07);zz0=z+R(-.008,.008)
        for t,f in [(0,.19),(.15,.831),(.36,1),(.68,.91),(1,.55)]:
            tx,ty,zz,rx,ry=neck(zz0+rise*t)
            o=V((tx+rx*cos(a),ty+ry*sin(a),zz))+n*(.003+.015*(1-t))
            rows.append([o+u*(v*f*width)+n*(.0035*(1-v*v)*f)+Z*(.005*v*v) for v in (-1,-.5,0,.5,1)])
        rings(rows,col,False,False)
        for k in range(8):
            v=(k+.5)*.5
            c=pick(color)
            tip=rows[1][int(v)].lerp(rows[1][int(v)+1],v%1)-Z*R(.004,.016)+n*.003
            ribbon([rows[3][2]+n*.002,rows[2][2].lerp(tip,.55)+n*.002,tip],[u*.00075,u*.001,u*.00001],c)
finish('Breast • overlapping vanes and down')
for h in (-1,1):
    ball((h*.253,.006,1.157),(.136,.42,.324),barring[0],36,(.19,h*.08,h*.18))
    for i in range(19):
        for j in range(16):
            a=-1.61+.194*(j+.5*(i%2))
            z=.893+i*.033
            f=sqrt(max(.015,1-((z-1.196)/.33)**2))
            o=V((h*(.257+.146*cos(a)*f),.017+sin(a)*.426*f+.13*(z-1.23),z))
            side=V((-sin(a)*h,cos(a)*1.4,0)).normalized()
            norm=V((h*cos(a),sin(a),0))
            color=pick(coverts) if i>=12 else pick(barring[:2])
            leaf(o+Z*.045,-Z*.104+norm*.018,side,.049,norm*.016,
                 lambda k,j:pick(barring[3:]) if i<12 and k in (3,6) else color,None,8,.23,.51)
finish('Shoulders • barred scapulars')
pivot=V((.095,-.54,2.316))
head=rig('Head • gaze',pivot)
for t,a,b,c in [(0,-.04,-.03,-.21),(6,.03,-.04,.07),(10,-.05,-.06,-.25),(12.9,-.035,.102,-.42),(13.67,.023,-.04,-.12),(14.48,.015,-.025,-.13),(15.35,.018,.11,-.27),(16.5,.02,.073,-.24),(17.22,-.04,-.07,-.45),(19.2,-.03,-.03,-.39),(21,-.01,-.065,-.08),(23.12,.05,.046,.12),(23.51,.05,-.052,-.15),(24.83,-.03,.037,-.34),(27.2,-.02,.09,-.12),(28,.013,-.03,.06),(30.1,-.02,-.02,-.29),(32,-.02,.018,-.23)]:
    key(head,'rotation_euler',t,(a,b,c))
def headpart(name):finish(name,head,origin=pivot)
mask=mat('Mask • black','080f14',0,.7,0,160)
white=mat('Facial skin','edead8',0,.69,.054,210)
iris=mat('Dark chestnut','4d2b19',.05,.28)
slate=mat('Keratin','796955',0,.48,0,170)
bill=mat('Bill tip','a99374',0,.46,0,110)
skull=[(-.029,-.55,2.38,.003,.002),(-.002,-.55,2.379,.062,.072),(.083,-.55,2.378,.107,.113),(.16,-.55,2.384,.115,.116),(.233,-.55,2.386,.099,.099),(.291,-.55,2.37,.068,.058),(.337,-.55,2.359,.029,.018),(.366,-.55,2.342,.001,.002)]
ss=smooth(skull,22)
def face_color(x,z):
    k=(x-.185)/.102
    if -.015<x<.31 and abs(z-2.402+.017*k)<.018+.015*(1-k*k):return mask
    if abs(k)<1.1 and 2.411+.026*(1-k*k)-.02*k<z<2.417+.043*(1-k*k)-.02*k:return white
    if -.141<x-.174<.089 and 2.316+.042*((x-.136)/.12)**2<z<2.38-.011*((x-.144)/.078)**2+.026*(x-.17):return white
    if .023<x<.294 and 2.34<z<2.426:return mask
    if x>.248 and z<2.406:return mask
    return pick(breast if z>2.345 else indigo)
rows=[]
for i,(x,y,z,r,d) in enumerate(ss):
    rows.append([V((x,y+r*cos(a),z+d*sin(a))) for a in np.linspace(0,2*pi,144,endpoint=False)])
rings(rows,lambda i,j:face_color(rows[min(i,len(ss)-1)][j].x,rows[min(i,len(ss)-1)][j].z))
for i in range(5000):
    j=random.randrange(3,len(ss)-29);a=R(0,2*pi)
    x,y,z,r,d=ss[j]
    n=V((0,cos(a),sin(a)))
    q=V((x,y+r*cos(a),z+d*sin(a)))
    c=face_color(x,q.z)
    if c==white:continue
    t=V((0,-sin(a),cos(a)))*.00082
    ribbon([q,q-X*.004+n*.0018,q-X*R(.005,.016)+n*R(.001,.004)],[t,t,t*.05],c)
profile([(.257,-.55,2.361,.069,.035),(.318,-.55,2.358,.052,.034),(.379,-.55,2.343,.032,.024),(.429,-.55,2.321,.015,.013),(.444,-.55,2.296,.0005,.001)],lambda i,j:slate if i<12 else bill,32,6,'x')
profile([(.236,-.55,2.322,.054,.024),(.303,-.55,2.319,.049,.017),(.399,-.55,2.314,.021,.011),(.435,-.55,2.306,.001,.001)],bill,32,6,'x')
for h in [-1,1]:
    def pt(x,y,z):return V((x,-.55+h*y,z))
    tube([pt(.26,.063,2.329),pt(.317,.051,2.329),pt(.374,.034,2.323),pt(.432,.012,2.308)],[.0038,.0031,.002,.0002],mask,7,4)
    ball(pt(.333,.047,2.363),(.018,.004,.005),mask,16,(0,.24,0))
    for r,dep,c in [(.035,.107,mask),(.029,.115,iris),(.022,.121,ink)]:
        ball(pt(.205,dep,2.40),(r,r*.45,r*.95),c,36)
    ball(pt(.215,.131,2.411),.004,catch,12)
    for k in range(23):
        a=pi*k/22
        q=pt(.204+.031*cos(a),.119,2.401+.029*sin(a))
        tube([q,q+V((.004*cos(a),h*.006,.007*sin(a)))],[.00073,.0001],mask,4)
headpart('Face • white cheek patch and dark eye')
for i in range(25):
    a=-1.052+.936*i/24
    v=V((sin(a),R(-.24,.24),cos(a)))
    side=V((cos(a),0,-sin(a)))
    b=V((R(.034,.1),-.55+R(-.029,.029),2.468))
    p=b+v*R(.226,.265)
    tube([b,b+v*.124+X*.011,p],[.0026,.00125,.002],mask,6,5)
    for k in range(24):
        w=(k-12)/12
        end=p+v*(.074-.018*w*w+R(-.005,.005))+side*(w*.024)
        ribbon([p-v*.023,p.lerp(end,.43),end],[side*.0007,side*.0015,side*.00065],
               lambda k,j:pick(indigo if k==1 else flank+breast))
headpart('Crest • fine shafts and filament tips')
