source('train')
group('03   /   Peacock • mantle & crown')
random.seed(189)
scale=palette('Scutes','514638 716354 615749 51483c',0,.69,0,93)
for h in (-1,1):
    x=h*.128
    y=-.43+h*.061
    tube([(x,y,.476),(x*.96,y+.128,.782),(x*.94,y+.076,.846),(x*.94,y,.99)],[.024,.019,.032,.067],scale[1],12,4)
    for j in range(18):
        ball((x,y+.0069*j-.009,.499+.0159*j),(.018,.013,.0075),pick(scale),12,(-.355,0,0))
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
    ball((h*.253,.006,1.157),(.132,.436,.319),barring[0],36,(.19,h*.08,h*.18))
    for i in range(19):
        for j in range(16):
            a=-1.61+.194*(j+.5*(i%2))
            z=.893+i*.033+R(-.011,.011)
            f=sqrt(max(.015,1-((z-1.196)/.33)**2))
            o=V((h*(.249+.149*cos(a)*f),.017+sin(a)*.426*f+.13*(z-1.23),z))
            side=V((-sin(a)*h,cos(a)*1.4,0)).normalized()
            norm=V((h*cos(a),sin(a),0))
            color=pick(coverts) if i>=12 else pick(barring[:2])
            leaf(o+Z*.045,-Z*.104+norm*.018,side,.049,norm*.016,
                 lambda k,j:pick(barring[3:]) if i<12 and k in (3,6) and rand()>.12 else color,None,8,.23,.51)
# Interleaved green coverts cover the junction between the wing and train.
for i in range(17):
    for j in range(15):
        a=pi*(j/14-.5)
        p=V((.289*sin(a),-.06+i*.039,.968+.482*cos(a)-i*.014))
        n=V((sin(a),0,cos(a)))
        side=V((cos(a),0,-sin(a)))
        leaf(p,Y*.177-Z*.051,side,.046,n*.038,pick(coverts),detail=8,flute=.25,power=.56)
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
    if .002<x<.31 and abs(z-2.402+.017*k)<.014+.015*(1-k*k):return mask
    if abs(k)<1.1 and 2.411+.026*(1-k*k)-.02*k<z<2.417+.043*(1-k*k)-.02*k:return white
    if -.141<x-.174<.089 and 2.316+.042*((x-.136)/.12)**2<z<2.38-.016*((x-.144)/.078)**2+.026*(x-.17):return white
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
