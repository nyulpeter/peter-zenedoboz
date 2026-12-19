# Zenedoboz alkatrészek STL-be írása (ASCII STL) - JAVÍTOTT V4
# A henger tengelye X-irányban van, a tüskék a fésű fogainak X pozíciójában.
# A henger tengelye Z=3.5-ben van (fésű fogak csúcsmagassága), sugar = 12 mm.
# Tüskék a henger felső felén: Z = 3.5 + 12 * sin(szög), Y = 12 * cos(szög)
# Dallam szerinti szögpozíciók: 4 sor, mindegyik egy hang, 90 mm hosszon.

import math

def write_stl(filename, triangles):
    with open(filename, 'w') as f:
        f.write('solid ' + filename + '\n')
        for tri in triangles:
            f.write('  facet normal 0 0 0\n')
            f.write('    outer loop\n')
            for v in tri:
                f.write(f'      vertex {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n')
            f.write('    endloop\n')
            f.write('  endfacet\n')
        f.write('endsolid ' + filename + '\n')
    print(f'Kész: {filename} ({len(triangles)} háromszög)')

def cylinder_tris(d, h, cx, cy, cz, fn=64, center=True):
    tris = []
    r = d / 2.0
    z0 = cz - h/2 if center else cz
    z1 = cz + h/2 if center else cz + h
    for i in range(fn):
        a0 = 2*math.pi*i/fn
        a1 = 2*math.pi*(i+1)/fn
        x0, y0 = r*math.cos(a0), r*math.sin(a0)
        x1, y1 = r*math.cos(a1), r*math.sin(a1)
        tris.append([[cx+x0, cy+y0, z0], [cx+x1, cy+y1, z0], [cx, cy, z0]])
        tris.append([[cx+x0, cy+y0, z1], [cx, cy, z1], [cx+x1, cy+y1, z1]])
        tris.append([[cx+x0, cy+y0, z0], [cx+x1, cy+y1, z0], [cx+x1, cy+y1, z1]])
        tris.append([[cx+x0, cy+y0, z0], [cx+x1, cy+y1, z1], [cx+x0, cy+y0, z1]])
    return tris

def box_tris(w, d, h, cx, cy, cz):
    tris = []
    hw, hd, hh = w/2, d/2, h/2
    corners = [
        [cx-hw, cy-hd, cz-hh], [cx+hw, cy-hd, cz-hh],
        [cx+hw, cy+hd, cz-hh], [cx-hw, cy+hd, cz-hh],
        [cx-hw, cy-hd, cz+hh], [cx+hw, cy-hd, cz+hh],
        [cx+hw, cy+hd, cz+hh], [cx-hw, cy+hd, cz+hh]
    ]
    faces = [
        [0,1,2,3], [4,5,6,7], [0,1,5,4],
        [2,3,7,6], [1,2,6,5], [0,3,7,4]
    ]
    for face in faces:
        tris.append([corners[face[0]], corners[face[1]], corners[face[2]]])
        tris.append([corners[face[0]], corners[face[2]], corners[face[3]]])
    return tris

def prism_tris(points_bottom, points_top):
    tris = []
    n = len(points_bottom)
    for i in range(n):
        j = (i+1)%n
        tris.append([points_bottom[i], points_bottom[j], points_top[j]])
        tris.append([points_bottom[i], points_top[j], points_top[i]])
    if n >= 3:
        for i in range(1, n-1):
            tris.append([points_bottom[0], points_bottom[i], points_bottom[i+1]])
            tris.append([points_top[0], points_top[i+1], points_top[i]])
    return tris

# ===== PARAMÉTEREK =====
# Doboz
box_w, box_d, box_h = 100, 100, 40
wall = 3

# Fésű (a v2/v3 kód alapján)
fesu_fog_poziciok = [-14.0, -11.4, -10.2, -9.0, -7.8, -6.6, -5.4, -4.2, -3.0, -1.8, -0.6, 0.6, 1.8, 3.0, 4.2, 5.4, 6.6, 7.8, 9.0, 10.2, 11.4, 14.0]
fesu_szelesseg = 28  # Y-irányban
fesu_vastagsag = 1.5
fog_magassag = 3.5
fog_alap_magassag = 2.0

# Henger
henger_hossz = 90  # X-irányban
henger_sugar = 12  # mm
henger_tengely_z = 3.5  # fésű fogak csúcsmagassága
henger_tengely_y = fesu_szelesseg/2 + henger_sugar + 2  # fésű felett, kis réssel

# Tüske paraméterek
tuske_hossz = 3.0
tuske_sugar_alap = 0.8
tuske_sugar_csucs = 0.2

# Dallam: 4 sor, mindegyik egy hang, 90 mm hosszon
# Minden sor = egy hang, 4 ütembenkénti ismétlés
# Szögek: 0° = fentről (Z+), 90° = hátulról (Y-), 180° = alulról (Z-), 270° = elölről (Y+)
# Kinyomáskor a tüske a fésű fog felett van -> 90° pozíció (Y = henger_tengely_y - henger_sugar, Z = henger_tengely_z)
# Dallamhangok szerinti pozíciók a hengeren (X = fog pozíció, szög = hang időzítése)
# 4 sor x 22 fog = 88 tüskék összesen

# Generálás: minden fog pozícióhoz 4 tüske (4 sor), egyenletes szögeltolással a dallam szerint
tuske_adatok = []  # (x, szög_fok)
sor_szam = 4
fog_szam = len(fesu_fog_poziciok)
for sor in range(sor_szam):
    for i, x in enumerate(fesu_fog_poziciok):
        # Minden sor eltolva: 0, 90, 180, 270 fok + fog index * kis eltolás
        szog = sor * 90 + (i * 360.0 / fog_szam / 4)  # egy sor = 1/4 fordulat
        tuske_adatok.append((x, szog))

# ===== ALKATRÉSZEK GENERÁLÁSA =====
all_tris = {}

# 1. Doboz alja
all_tris['doboz_alja.stl'] = box_tris(box_w, box_d, wall, 0, 0, wall/2)

# 2. Doboz fedő
all_tris['doboz_fedo.stl'] = box_tris(box_w, box_d, wall, 0, 0, box_h - wall/2)

# 3. Henger tüskékkel
henger_tris = cylinder_tris(henger_sugar*2, henger_hossz, 0, henger_tengely_y, henger_tengely_z, fn=64, center=True)
# Tüskék hozzáadása
for x, szog_fok in tuske_adatok:
    szog = math.radians(szog_fok)
    # Tüske bázis a henger felületén
    base_y = henger_tengely_y + henger_sugar * math.cos(szog)
    base_z = henger_tengely_z + henger_sugar * math.sin(szog)
    # Tüske iránya: kifelé a henger tengelytől
    dir_y = math.cos(szog)
    dir_z = math.sin(szog)
    tip_y = base_y + tuske_hossz * dir_y
    tip_z = base_z + tuske_hossz * dir_z
    # Tüske keresztmetszet: 4 csúcsú gúla (négyzet alapú)
    # Lokális tengelyek: X = henger tengely, Y/Z = merőlegesek
    # Két merőleges vektor a tüske irányához
    if abs(dir_y) > abs(dir_z):
        perp1 = (0, -dir_z, dir_y)
    else:
        perp1 = (0, 1, 0)
    perp1_len = math.sqrt(perp1[1]**2 + perp1[2]**2)
    perp1 = (0, perp1[1]/perp1_len, perp1[2]/perp1_len)
    perp2 = (0, -perp1[2], perp1[1])
    # Alap négyzet
    hw = tuske_sugar_alap
    base_corners = [
        (x, base_y + perp1[1]*hw + perp2[1]*hw, base_z + perp1[2]*hw + perp2[2]*hw),
        (x, base_y + perp1[1]*hw - perp2[1]*hw, base_z + perp1[2]*hw - perp2[2]*hw),
        (x, base_y - perp1[1]*hw - perp2[1]*hw, base_z - perp1[2]*hw - perp2[2]*hw),
        (x, base_y - perp1[1]*hw + perp2[1]*hw, base_z - perp1[2]*hw + perp2[2]*hw),
    ]
    # Csúcs
    tip = (x, tip_y, tip_z)
    # Tüske oldalak
    for i in range(4):
        j = (i+1)%4
        henger_tris.append([base_corners[i], base_corners[j], tip])
    # Alap (henger felületén) - nem kell, benne van a hengerben
all_tris['henger_tuskekkel.stl'] = henger_tris

# 4. Fésű
fesu_tris = []
# Fésű alapváz
fesu_tris.extend(box_tris(max(fesu_fog_poziciok)-min(fesu_fog_poziciok)+4, fesu_szelesseg, fog_alap_magassag, 0, fesu_szelesseg/2, fog_alap_magassag/2))
# Fogak
for x in fesu_fog_poziciok:
    fog_tris = prism_tris(
        [(x-fesu_vastagsag/2, 0, 0), (x+fesu_vastagsag/2, 0, 0), (x+fesu_vastagsag/2, fesu_szelesseg, 0), (x-fesu_vastagsag/2, fesu_szelesseg, 0)],
        [(x-fesu_vastagsag/2, 0, fog_magassag), (x+fesu_vastagsag/2, 0, fog_magassag), (x+fesu_vastagsag/2, fesu_szelesseg, fog_magassag), (x-fesu_vastagsag/2, fesu_szelesseg, fog_magassag)]
    )
    fesu_tris.extend(fog_tris)
all_tris['fesu.stl'] = fesu_tris

# 5. Fogaskerék (egyszerűsített)
fogaskerek_tris = cylinder_tris(20, 5, 0, -30, 2.5, fn=24, center=True)
all_tris['fogaskerek_alap.stl'] = fogaskerek_tris
all_tris['fogaskerek_teljes.stl'] = fogaskerek_tris

# ===== MENTÉS =====
for fname, tris in all_tris.items():
    write_stl(fname, tris)

print('\nÖsszes STL fájl elkészült.')