"""Stratified wet rock, gravel and short grasses along the bird's perch."""
def broken_shelf():
    group('13   /   Gravel • near edge')
    # Keep the leg contacts intact. Thin subsidiary layers step down into
    # the pond, with silt between them and rushes in the deeper crevices.
    state=random.getstate()
    random.seed(441)
    for j in range(49):
        x=R(-1.41,1.401)
        reach=max(.15,1-(x/1.62)**2)**.64
        y=-.39-reach*R(.791,1.071)
        rock(x,y,-.012,R(.093,.326),R(.085,.25),reach*R(.076,.33),pick(moss+rocks))
    perch=finish('Perch • flaking ledges')
    sub=perch.modifiers.new('Eroded rims','SUBSURF')
    sub.levels=2;sub.render_levels=2
    mod=perch.modifiers.new('Flakes','DISPLACE')
    mod.texture=roughness;mod.strength=.106
    # Cast down onto the eroded outcrops so there are no hovering seeds
    # or pebbles on the irregular surface.
    graph=bpy.context.evaluated_depsgraph_get()
    lamp=perch.evaluated_get(graph)
    platform=islands.evaluated_get(graph)
    loam=palette('Grit • warm grey','908467 5e5138 706151 332e25 524534',0,.741,0,233)
    new=palette('Shale • new growth','698020 465018 74853f 385119 96a54f',0,.66,.018)
    def cast(x,y):
        o=V((x,y,1))
        hits=[p for ok,p,n,k in (o1.ray_cast(o,-Z) for o1 in (lamp,platform)) if ok]
        return max(hits,key=lambda p:p.z) if hits else None
    for j in range(320):
        q=cast(R(-1.65,1.65),R(-1.64,-.616))
        if q is None or q.z<.028 or (abs(q.x)<.41 and q.y>-.73):continue
        if rand()<.36:
            for n in range(8):
                v=V((R(-1,1),R(-1,1),R(.52,1.758))).normalized()
                leaf(q-Z*.006,v*R(.028,.127),v.cross(Z),R(.0019,.0076),
                     Z*.021,pick(new),detail=6,flute=.47)
        else:
            for n in range(6):
                a,b=q.x+R(-.1,.1),q.y+R(-.051,.051)
                r=R(.006,.024)
                pt=cast(a,b)
                if pt is not None and pt.z>.016:
                    ball(pt,(r,r*.68,r*.579),pick(loam),7,rough=.318)
    finish('Grit • rooted in rock')
    random.setstate(state)

broken_shelf()
