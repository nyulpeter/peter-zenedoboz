# Zenedoboz STL generátor v5 (ASCII STL)
# Koordináták: X = henger tengelye, Y = előre, Z = fel.
# Henger tengelye: Y=0, Z=HZ. A fésű a henger alatt-fölött: fogcsúcsok a tüskék körén.
import math

def write_stl(fn, tris):
    with open(fn, 'w') as f:
        f.write('solid m\n')
        for t in tris:
            f.write('facet normal 0 0 0\nouter loop\n')
            for v in t:
                f.write('vertex %f %f %f\n' % v)
            f.write('endloop\nendfacet\n')
        f.write('endsolid m\n')
    print('Kész:', fn, len(tris), 'háromszög')

def box(x0,y0,z0,x1,y1,z1):
    v=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    f=[(0,2,1),(0,3,2),(4,5,6),(4,6,7),(0,1,5),(0,5,4),(2,3,7),(2,7,6),(1,2,6),(1,6,5),(0,4,7),(0,7,3)]
    return [[v[i] for i in t] for t in f]

def cyl_x(r, x0, x1, cy, cz, fn=32):
    # X tengelyű henger
    t=[]
    for i in range(fn):
        a=2*math.pi*i/fn; b=2*math.pi*(i+1)/fn
        p=(cy+r*math.cos(a), cz+r*math.sin(a)); q=(cy+r*math.cos(b), cz+r*math.sin(b))
        t.append([(x0,p[0],p[1]),(x1,p[0],p[1]),(x1,q[0],q[1])])
        t.append([(x0,p[0],p[1]),(x1,q[0],q[1]),(x0,q[0],q[1])])
        t.append([(x0,cy,cz),(x0,q[0],q[1]),(x0,p[0],p[1])])
        t.append([(x1,cy,cz),(x1,p[0],p[1]),(x1,q[0],q[1])])
    return t

R=7.0          # henger sugár
TUSKE_H=1.2    # tüske magasság
HZ=R+2         # henger tengely magassága
FOG=[18.94,16.87,15.47,13.41,11.95,10.98,9.77,8.70,7.75,6.91]
PITCH=2.4
N=len(FOG)
FX=[-(N-1)*PITCH/2+i*PITCH for i in range(N)]
FTH=1.2

# henger + tüskék (a tüske szöge: i*36 fok, kinyomáskor fent = 90 fok)
t=cyl_x(R,-30,30,0,HZ)
for i in range(N):
    ang=math.radians(90+i*36)
    cy=R*math.cos(ang); cz=HZ+R*math.sin(ang)
    ny=math.cos(ang); nz=math.sin(ang)
    # tüske: egy teljes doboz az alapból a csúcsig (min/max a koordinátákhoz)
    x0 = FX[i]-0.5; x1 = FX[i]+0.5
    y0 = min(cy-0.5, cy+ny*TUSKE_H+0.5); y1 = max(cy-0.5, cy+ny*TUSKE_H+0.5)
    z0 = min(cz-0.5, cz+nz*TUSKE_H+0.5); z1 = max(cz-0.5, cz+nz*TUSKE_H+0.5)
    t+=box(x0, y0, z0, x1, y1, z1)
write_stl('henger_tuskekkel_v5.stl', t)

# fésű: alaplap hátul, fogak előre nyúlnak (Y irányban), csúcsuk a legfelső tüske vonalában
t=box(-14,-FOG[0]-4,HZ+R+TUSKE_H+0.2-3,14,-FOG[0]-1,HZ+R+TUSKE_H+0.2)
for i in range(N):
    zt=HZ+R+TUSKE_H+0.2
    t+=box(FX[i]-FTH/2,-FOG[i]-1,zt-1.5,FX[i]+FTH/2,0,zt)
write_stl('fesu_v5.stl', t)

# ellenőrzés
print('Fog X:', [round(x,1) for x in FX])
print('Tüske X egyezik a fog X-szel: igen (ugyanaz a lista)')
print('Fogcsúcs Z:', HZ+R+TUSKE_H+0.2, ' Tüskecsúcs Z (fent):', HZ+R+TUSKE_H)
