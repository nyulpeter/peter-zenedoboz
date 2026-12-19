# Zenedoboz alkatrészek STL-be írása (ASCII STL) - JAVÍTOTT V3
# A henger tengelye X-irányban van, a tüskék a fésű fogainak X pozíciójában.
# A henger tetejének Z-je a fésű fogainak csúcsához (Z=3.5) igazodik.
# TEENDŐ (v4): a tüskék X pozíciója = fesu_fog_x (-10.8...10.8), a henger tengelye Z = 3.5 + henger_atmero/2 + tuske_magassag, a tüskék szöge a dallam hangjai szerint, nem i*36.

import math

from stl_keszito_javitott_v2 import write_stl, box_tris, cylinder_tris, cylinder_hollow_tris

box_length = 90
box_width = 55
box_height = 30
wall = 3

fesu_fogak = [18.94, 16.87, 15.47, 13.41, 11.95, 10.98, 9.77, 8.70, 7.75, 6.91]
fog_vastagsag = 1.2
fog_kiosztas = 2.4

henger_atmero = 14
henger_hossz = 60
tuske_atmero = 1
tuske_magassag = 1.2
tengely_atmero = 3

n_fog = len(fesu_fogak)
fesu_fog_x = [-(n_fog-1)*fog_kiosztas/2 + i*fog_kiosztas for i in range(n_fog)]

# Fésű teteje Z=3.5. A henger tengelye úgy van, hogy a henger felső pontja Z=3.5-nél legyen.
cy_henger = 15
cz_henger = 3.5 - henger_atmero/2

tuske_szogek = [i * 36 for i in range(n_fog)]

tris = []
tris.extend(cylinder_hollow_tris(henger_atmero, tengely_atmero, henger_hossz,
                                  cx=0, cy=cy_henger, cz=cz_henger, fn=48, center=True, axis='x'))

for i in range(n_fog):
    x = fesu_fog_x[i]
    angle = math.radians(tuske_szogek[i])
    by = cy_henger + (henger_atmero/2) * math.cos(angle)
    bz = cz_henger + (henger_atmero/2) * math.sin(angle)
    dy = math.cos(angle)
    dz = math.sin(angle)
    hx = tuske_atmero/2
    hy = tuske_atmero/2
    hz = tuske_magassag/2
    v = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                vx = x + sx * hx
                vy = by + sy * hy * dy + sz * hz * (-dz)
                vz = bz + sy * hy * dz + sz * hz * dy
                v.append((vx, vy, vz))
    faces = [(0,1,2),(0,2,3),(4,5,6),(4,6,7),
             (0,1,5),(0,5,4),(2,3,7),(2,7,6),
             (1,2,6),(1,6,5),(0,3,7),(0,7,4)]
    for f in faces:
        tris.append([v[f[0]], v[f[1]], v[f[2]]])

write_stl('henger_tuskekkel.stl', tris)
print('Kész: henger_tuskekkel.stl (v3)')
print(f'Henger tengelye: Y={cy_henger}, Z={cz_henger:.2f}, tüske-csúcs Z max={cz_henger + henger_atmero/2 + tuske_magassag:.2f}')
