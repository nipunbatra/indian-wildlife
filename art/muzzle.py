"""One skin around the mandible, muzzle and cheek, including the lip fold."""
def chital_head(parent,pivot,coat,stag):
    # Longitudinal stations. Last three columns are the height, colour
    # coordinate and depth of the cleft between the lips.
    stations=[
        (-1.217,1.672,1.678,.007, 54,1042,1063,1.673,1058,0),
        (-1.208,1.648,1.707,.044, 79, 987,1118,1.653,1111,0),
        (-1.194,1.634,1.719,.057,110, 965,1134,1.642,1131,.12),
        (-1.179,1.619,1.724,.061,145, 953,1152,1.64,1136,.74),
        (-1.159,1.61,1.731,.064,199, 934,1176,1.639,1137,1),
        (-1.115,1.604,1.758,.069,299, 872,1199,1.646,1124,.96),
        (-1.071,1.61,1.786,.074,393, 811,1202,1.654,1105,.7),
        (-1.046,1.617,1.807,.081,451, 783,1197,1.665,1082,.31),
        (-1.018,1.621,1.827,.089,532, 745,1194,1.663,1091,0),
        (-.978,1.628,1.863,.106,666,641,1192,1.679,1083,0),
        (-.93,1.637,1.902,.127,823,608,1197,1.687,1084,0),
        (-.858,1.653,1.945,.144,996,612,1213,1.725,1081,0),
        (-.775,1.686,1.936,.133,1130,623,1226,1.752,1071,0),
        (-.706,1.734,1.912,.091,1205,645,1195,1.78,1054,0),
        (-.648,1.813,1.82,.002,1248,794,842,1.815,832,0)]
    # Each side has an explicit row at the lip. Concentrate samples near
    # that boundary so drawing the chin down cannot leave a hole in profile.
    rows=[];pixels=[];dye=[];hinges=[]
    for x,b,t,r,u,top,bot,line,v,depth in smooth(stations,12):
        row=[]
        fold=max(0,depth)
        f=min(1,max(0,(-x-.962)/.062))
        for i in range(144):
            # Angle from the ventral pole towards the bridge.
            j=min(i,144-i)
            if j<=22:
                z=b+(line-b)*(1-cos(j*pi/44))
                tex=bot+(v-bot)*(z-b)/max(.001,line-b)
            else:
                l=(j-22)/50
                z=line+(t-line)*(1-cos(l*pi/2)+.71*l*(1-l))
                tex=v+(top-v)*(z-line)/(t-line)
            # Retain the orbit's original radial correspondence at the eye.
            radial=.5*(1-cos(pi*j/72))
            z=z*f+(1-f)*(b+radial*(t-b))
            tex=tex*f+(1-f)*(bot+radial*(top-bot))
            s=(z-line)
            groove=fold*exp(-(s/.0034)**2)
            breadth=r*sqrt(max(0,1-((2*z-b-t)/(t-b))**2))
            breadth+=fold*(.0033*exp(-((s+.009)/.007)**2)-.0069*exp(-(s/.005)**2))
            row.append(V((x,(1 if i<72 else -1)*breadth,z)))
            # Keep the pale ground beyond the atlas silhouette off the chin.
            # Keep the entire painted iris underneath the articulated eye.
            a=(x+.926)/.0291
            b0=(z-1.849-.002*a)/.0182
            zone=exp(-((a+.16)/1.69)**2-((b0+.78)/1.89)**2)
            base=u+max(0,133-u)*min(1,max(0,(1.656-z)/.014))
            pixels.append((base-10*zone,tex+22*zone))
            chin=min(1,max(0,(line-z)/.021))*min(1,max(0,(-x-.94)/.084))
            # The short pale hairs under the lips continue to the jaw.
            white=min(1.,max(0.,(b+.037+.012*sin(47*x)-z)/.033))
            white*=min(1.,max(0.,(-.893-x)/.127))*min(1.,max(0.,(x+1.204)/.05))
            chin=max(chin,white)
            light=(1-.68*groove)*(1+1.31*chin)
            dye.append((light,light*(1+.073*chin),light*(1+.19*chin),1))
            hinges.append(float(line))
        rows.append(row)
    rings(rows,coat)
    rng=random.Random(1188)
    for k in range(44600):
        i=rng.randrange(5,len(rows)-6)
        j=rng.randrange(71,144)
        a=rows[i][j]; c=rows[i][(j+1)%144]
        n=(c-a).cross(rows[i+1][j]-a).normalized()
        if n.y>0:n=-n
        q=a.lerp(c,rng.random())
        if q.x<-1.172 and q.z>1.644:continue
        if -.946<q.x<-.896 and q.z>1.825:continue
        axis=(X+Z*rng.uniform(-.69,.19))
        length=rng.uniform(.002,.006)
        # A soft fringe underneath the chin, following the same skin keys.
        if q.z<1.647:length*=1.79
        if q.x>-.925 and q.z<1.779:
            axis=V((.86,rng.uniform(-.26,.22),rng.uniform(-1.1,-.42)))
            length*=3.62
        if -.921<q.x<-.694 and q.z<1.793:
            # Flatten the boundary against the throat with a ruff of
            # longer, coarser, backward-pointing hairs.
            weight=min(1.,max(0.,(1.774+.491*(q.x+.755)-q.z)/.057))
            weight*=min(1.,max(0.,(q.x+.92)/.065))
            for _ in range(3):
                a=V((rng.uniform(.006,.022),-rng.uniform(.003,.011),-rng.uniform(.006,.023)))
                if rng.random()>weight: continue
                a*=.32+.53*weight
                strand=q+n*.0002
                shaft=a.cross(n+Y*.41).normalized()*rng.uniform(.00014,.00038)
                ribbon([strand,strand+a*.47+n*.002,strand+a],
                       [shaft,shaft*.58,shaft*.04],coat)
                idx=i*144+j
                pixels.extend([pixels[idx]]*6)
                hinges.extend([hinges[idx]]*6)
                dye.extend([dye[idx]]*6)
        d=(axis-n*axis.dot(n))*length
        width=n.cross(axis).normalized()*rng.uniform(.000115,.000265)
        root=q+n*.00008
        ribbon([root,root+d*.54+n*.00089,root+d+n*.0015],[width,width*.7,width*.027],coat)
        idx=i*144+j
        pixels.extend([pixels[idx]]*6)
        hinges.extend([hinges[idx]]*6)
        dye.extend([dye[idx]]*6)
    head=attach_uv(finish('Chital • cheeks, poll and muzzle',parent,origin=pivot),pixels)
    tone(head,coat,dye)

    # One asymmetric circuit per bolus. First lower the jaw, then carry it
    # across during the grinding stroke. The return occurs with the lips shut.
    curves=[[] for i in range(4)]
    def cycle(t,amplitude,side,period):
        for f,gape,travel,press in [(0,0,0,0),(.16,.38,-.24,0),(.38,1,-.71,.03),
                                    (.57,.69,-1,.21),(.78,.17,.63,1),(.9,.03,.46,.43)]:
            sec=t+period*f
            for k,v in enumerate([gape,travel*side,press,press*side]):
                curves[k].append((sec,v*amplitude))
    bouts=([(1.,4),(6.49,3),(13.01,6),(24.15,3),(30.09,2)] if stag else
           [(.11,5),(5.08,4),(8.45,3),(11.79,2),(18.91,5),(24.36,2),(28.18,5)])
    for n,(t,count) in enumerate(bouts):
        for k in range(count):
            period=(.674+.072*sin(k*3.75+n*2.6))*(1.08 if stag else 1)
            cycle(t,(.63 if stag else .86)+.111*cos(k*2.2+n),(-1)**n,period)
            t+=period
        for c in curves:c.append((t,0))
    x,y,z=vertex_array(head).T
    height=z-np.array(hinges)
    jaw=ease((.014-height)/.034)*ease((-.759-x)/.146)*ease((x+1.209)/.039)
    # At the hinge, weight the cheek more gradually than the front lip.
    cheek=np.exp(-((x+.952)/.082)**2-((z-1.698)/.073)**2)
    angle=.045*jaw
    flex(head,'Lower mandible',lambda *_:((1.785-z)*angle,0,(x+.831)*angle),curves[0])
    flex(head,'Grinding stroke',lambda *_:(-.0039*jaw,.025*(x+.833)*jaw,0),curves[1])
    flex(head,'Masseter',lambda *_:(.002*cheek,.068*y*cheek,.0032*cheek),curves[2])
    flex(head,'Working cheek',lambda *_:(0,.0037*cheek,0),curves[3])
    swallow=np.exp(-((x+.865)/.091)**2-((z-1.666)/.055)**2)
    flex(head,'Swallow',lambda *_:(.003*swallow,0,.008*swallow),
         [(0,0),(10.65,0),(10.86,1),(11.03,-.25),(11.24,0),(12.61,0),(12.79,.48),(12.97,0)])
    return head
