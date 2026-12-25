"""Animate the flexible tops of the sedges with two crossing wave fronts."""
for plant in [o for o in S.objects if o.name.startswith(('Bank • clumps','Near bank • leaves','Scattering sedge','Reeds • light'))]:
    for j,(rate,k) in enumerate(((1.86,3.26),(2.86,-1.73))):
        def wind(x,y,z):
            long_blade=plant.name.startswith(('Scattering','Reeds'))
            a=ease((z-.067)/(.574 if long_blade else .285))
            bend=a*np.sin(k*x+1.62*y+j*2.84)
            return .065*bend,.018*bend,-.004*a
        sample=[(i/6,(.53+.35*sin(.37*i/6+1))*sin(i/6*rate+j*1.76)) for i in range(193)]
        flex(plant,'Sedge tips '+str(j+1),wind,sample)
