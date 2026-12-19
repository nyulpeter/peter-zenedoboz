# Zenedoboz alkatrészek STL-be írása OpenSCAD nélkül (ASCII STL) - JAVÍTOTT V2
# Méretek mm-ben. Henger tengelye X-irányban, fésű párhuzamosan X-vel.
# Tüskék a henger felületén: X = fésűfog X, szöggal elhelyezve a dallamhoz.

import math

def write_stl(filename, triangles):
    """ASCII STL fájl írása."""
    with open(filename, 'w') as f:
        f.write('solid model\n')
        for tri in triangles:
            f.write('  facet normal 0 0 0\n')
            f.write('    outer loop\n')
            for v in tri:
                f.write(f'      vertex {v[0]} {v[1]} {v[2]}\n')
            f.write('    endloop\n')
            f.write('  endfacet\n')
        f.write('endsolid model\n')
    print(f'Kész: {filename} ({len(triangles)} háromszög)')

def box_tris(x0, y0, z0, x1, y1, z1):
    """Téglatest háromszögei."""
    v = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),
         (x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    faces = [(0,1,2),(0,2,3),(4,5,6),(4,6,7),
             (0,1,5),(0,5,4),(2,3,7),(2,7,6),
             (1,2,6),(1,6,5),(0,3,7),(0,7,4)]
    return [[v[i] for i in face] for face in faces]

def cylinder_tris(d, h, cx=0, cy=0, cz=0, fn=24, center=True, axis='x'):
    """Henger háromszögei (oldal + tetelek) az adott tengely mentén."""
    r = d/2
    if center:
        t0 = -h/2
        t1 = h/2
    else:
        t0 = 0
        t1 = h
    tris = []
    for i in range(fn):
        a1 = 2*math.pi*i/fn
        a2 = 2*math.pi*(i+1)/fn
        y1 = r*math.cos(a1)
        z1 = r*math.sin(a1)
        y2 = r*math.cos(a2)
        z2 = r*math.sin(a2)
        if axis == 'x':
            # henger X tengely mentén
            tris.append([(cx+t0, cy+y1, cz+z1), (cx+t0, cy+y2, cz+z2), (cx+t1, cy+y2, cz+z2)])
            tris.append([(cx+t0, cy+y1, cz+z1), (cx+t1, cy+y2, cz+z2), (cx+t1, cy+y1, cz+z1)])
            # tetelek
            tris.append([(cx+t0, cy, cz), (cx+t0, cy+y2, cz+z2), (cx+t0, cy+y1, cz+z1)])
            tris.append([(cx+t1, cy, cz), (cx+t1, cy+y1, cz+z1), (cx+t1, cy+y2, cz+z2)])
        elif axis == 'z':
            # henger Z tengely mentén (eredeti)
            tris.append([(cx+y1, cy+z1, cz+t0), (cx+y2, cy+z2, cz+t0), (cx+y2, cy+z2, cz+t1)])
            tris.append([(cx+y1, cy+z1, cz+t0), (cx+y2, cy+z2, cz+t1), (cx+y1, cy+z1, cz+t1)])
            tris.append([(cx, cy, cz+t0), (cx+y2, cy+z2, cz+t0), (cx+y1, cy+z1, cz+t0)])
            tris.append([(cx, cy, cz+t1), (cx+y1, cy+z1, cz+t1), (cx+y2, cy+z2, cz+t1)])
    return tris

def cylinder_hollow_tris(d_outer, d_inner, h, cx=0, cy=0, cz=0, fn=24, center=True, axis='x'):
    """Üres henger (cső) háromszögei."""
    tris = []
    tris.extend(cylinder_tris(d_outer, h, cx, cy, cz, fn, center, axis))
    inner = cylinder_tris(d_inner, h, cx, cy, cz, fn, center, axis)
    for tri in inner:
        tris.append([tri[0], tri[2], tri[1]])  # normál fordítása
    return tris

# ===== PARAMÉTEREK =====
box_length = 90      # X
box_width = 55       # Y
box_height = 30      # Z
wall = 3

fesu_fogak = [18.94, 16.87, 15.47, 13.41, 11.95, 10.98, 9.77, 8.70, 7.75, 6.91]
fog_vastagsag = 1.2
fog_kiosztas = 2.4

henger_atmero = 14
henger_hossz = 60
tuske_atmero = 1
tuske_magassag = 1.2

tengely_atmero = 3

fogaskerek_modul = 0.8
fogak_szama = 24
fogaskerek_vastagsag = 4

kurbli_hossz = 25
kurbli_vastagsag = 4

n_fog = len(fesu_fogak)
fesu_hossz = n_fog * fog_kiosztas + 4
fesu_szelesseg = 8
fesu_alap_vastag = 2

# FÉSŰ FOGAK X POZÍCIÓI
fesu_fog_x = [-(n_fog-1)*fog_kiosztas/2 + i*fog_kiosztas for i in range(n_fog)]
# [-10.8, -8.4, -6.0, -3.6, -1.2, 1.2, 3.6, 6.0, 8.4, 10.8]

# Henger pozíciója: tengely X-irányban, középpont (0, cy_henger, cz_henger)
# Fésű fogai: alap Z=0..2, fogak Z=2..3.5, Y = 8 + fog_hossz/2 .. 8 + fog_hossz
# Henger sugar = 7. Kinyomáskor tüskécske teteje = fog teteje (Z≈3.5).
# Tehát henger középpont Z = 3.5 - 7 = -3.5
# Y irányban: fog teteje Y = 8 + fog_hossz. Tüské kinyomáskor (szög 90°) Y = cy_henger + 7.
# Legrovidebb fog (6.91) teteje Y≈14.9. Legnagyobb (18.94) teteje Y≈26.9.
# Válasszuk cy_henger = 15, akkor kinyomáskor Y=22, elfogadható.
cy_henger = 15
cz_henger = -3.5

# Dallam: minden foghoz egy töredék, tüskék szögbeli elhelyezése a henger körül
# 10 fog, 10 dübörgés egy fordulaton -> 36° köztük. De a dallam ritmusa szerint kell.
# Egyszerűsítés: egyenletes 36° lépés, de X pozíció = fog X.
# Valós dallamhoz: töredékek -> szög = idő * 360° / fordulató_idő
# Most: minden fog egy dübörgés, egyenletesen elosztva.
tuske_szogek = [i * 36 for i in range(n_fog)]  # fok, 0=fel, 90=jobb, 180=le, 270=bal
# Kinyomás szög: 90° (tüské tetején). Dallam írásakor igazítani.

# ===== 1. DOBOZ ALJA =====
tris = []
tris.extend(box_tris(-box_length/2, -box_width/2, 0,
                      box_length/2, box_width/2, box_height))
tris_inner = box_tris(-box_length/2 + wall, -box_width/2 + wall, wall,
                       box_length/2 - wall, box_width/2 - wall, box_height)
for tri in tris_inner:
    tris.append([tri[0], tri[2], tri[1]])
# tengely lyukak az oldalfalakon (Y irányban)
for side_y in [-box_width/2, box_width/2]:
    hole_tris = cylinder_hollow_tris(tengely_atmero + 0.4, tengely_atmero, box_width + 2,
                                      cx=side_y, cy=0, cz=box_height/2, fn=24, center=True, axis='y')
    for tri in hole_tris:
        tris.append([tri[0], tri[2], tri[1]])
write_stl('doboz_alja.stl', tris)

# ===== 2. DOBOZ FEDŐ =====
tris = []
fedo_vastag = 3
tris.extend(box_tris(-box_length/2, -box_width/2, 0,
                      box_length/2, box_width/2, fedo_vastag))
tris_inner = box_tris(-box_length/2 + wall, -box_width/2 + wall, 0.5,
                       box_length/2 - wall, box_width/2 - wall, fedo_vastag - 0.5)
for tri in tris_inner:
    tris.append([tri[0], tri[2], tri[1]])
write_stl('doboz_fedo.stl', tris)

# ===== 3. HENGER TÜSKEKKEL (X tengely) =====
tris = []
# henger törzse (üres, tengely lyuk X-irányban)
tris.extend(cylinder_hollow_tris(henger_atmero, tengely_atmero, henger_hossz,
                                  cx=0, cy=cy_henger, cz=cz_henger, fn=48, center=True, axis='x'))
# tüskék - fésűfog X pozíciókban, dallam szerinti szögekben
for i in range(n_fog):
    x = fesu_fog_x[i]
    angle_deg = tuske_szogek[i]
    angle = math.radians(angle_deg)
    # tüské bázisa a henger felületén
    base_y = cy_henger + (henger_atmero/2) * math.cos(angle)
    base_z = cz_henger + (henger_atmero/2) * math.sin(angle)
    # tüské iránya: kifelé a henger tengelyétől (radiális)
    dy = math.cos(angle)
    dz = math.sin(angle)
    # tüské mint kis henger X-irányban (hossza = tuske_magassag)
    tuske_tris = cylinder_tris(tuske_atmero, tuske_magassag,
                                cx=x, cy=base_y, cz=base_z, fn=12, center=False, axis='x')
    # eltolás a kifelé irányba (Y,Z síkban) - de a cylinder_tris center=False esetén X-irányban 0..h
    # A tüské iránya Y,Z síkban, de a cylinder_tris axis='x' X mentén csinálja.
    # Helyette: csúcsú tűskék egyszerűsített téglatestként vagy kúpként.
    # Egyszerűsítés: kis téglatest a felületen, kifelé nézve.
    # Vagy: cylinder_tris axis='x' de elforgatva? Túl bonyolult.
    # Helyette: két háromszög alapú pyramis (tetraéder) a felületen.
    # De maradjuk a hengert, csak nem toljuk el, hiszen center=False X-ben 0..1.2.
    # A tüské hossza X-irányban 1.2mm, de kell Y,Z irányban.
    # Javítás: cylinder_tris axis='x' ad X-irányú hengert. Tüskéknek Y,Z irányban kell hosszúsága.
    # Így cylinder_tris axis='y' vagy 'z'? De a henger felülete merőleges X-re.
    # Legegyszerűbb: manuálisan csináljuk a tüskéket 4 háromszögből (kis tetraéder).
    # Vagy: cylinder_tris axis='y' de elforgatva 90° X körül? Ne.
    # ÚJ MÓDSZER: tüskék = kis téglatestek a henger felületén, kifelé nézve.
    pass

# ÚJRAÍRÁS: tüskék manuálisan
for i in range(n_fog):
    x = fesu_fog_x[i]
    angle_deg = tuske_szogek[i]
    angle = math.radians(angle_deg)
    # bázis pont a henger felületén
    by = cy_henger + (henger_atmero/2) * math.cos(angle)
    bz = cz_henger + (henger_atmero/2) * math.sin(angle)
    # kifelé irány
    dy = math.cos(angle)
    dz = math.sin(angle)
    # tüské méretek
    tx = tuske_atmero  # X vastagság
    ty = tuske_atmero  # Y vastagság
    tz = tuske_magassag  # kifelé hossza
    # 8 csúcs a tüské téglatestének (középpont by,bz, x)
    hx = tx/2
    hy = ty/2
    hz = tz/2
    # lokális tengelyek: X, Y' (merőleges kifelé), Z' (merőleges Y' és X)
    # Y' = (dy, dz), Z' = (-dz, dy)
    vy_y = dy
    vy_z = dz
    vz_y = -dz
    vz_z = dy
    # 8 csúcs:
    v = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                vx = x + sx * hx
                vy = by + sy * hy * vy_y + sz * hz * vy_z
                vz = bz + sy * hy * vz_y + sz * hz * vz_z
                v.append((vx, vy, vz))
    # 6 lap -> 12 háromszög
    faces = [(0,1,2),(0,2,3),(4,5,6),(4,6,7),
             (0,1,5),(0,5,4),(2,3,7),(2,7,6),
             (1,2,6),(1,6,5),(0,3,7),(0,7,4)]
    for face in faces:
        tris.append([v[face[0]], v[face[1]], v[face[2]]])

write_stl('henger_tuskekkel.stl', tris)

# ===== 4. FÉSŰ =====
tris = []
# alaplap
tris.extend(box_tris(-fesu_hossz/2, -fesu_szelesseg/2, 0,
                      fesu_hossz/2, fesu_szelesseg/2, fesu_alap_vastag))
# fogak
for i in range(n_fog):
    x = fesu_fog_x[i]
    y_center = fesu_szelesseg/2 + fesu_fogak[i]/2 + 4
    fog_tris = box_tris(x - fog_vastagsag/2, y_center - fesu_fogak[i]/2, fesu_alap_vastag,
                         x + fog_vastagsag/2, y_center + fesu_fogak[i]/2, fesu_alap_vastag + 1.5)
    tris.extend(fog_tris)
write_stl('fesu.stl', tris)

# ===== 5. FOGASKEREK (teljes, fogakkal) =====
tris = []
r_prim = fogak_szama * fogaskerek_modul / 2
r_add = fogaskerek_modul
r_ded = 1.25 * fogaskerek_modul
r_tip = r_prim + r_add
r_root = r_prim - r_ded

fn_gear = fogak_szama * 4
for i in range(fogak_szama):
    a1 = 2*math.pi*i/fogak_szama - math.pi/fogak_szama
    a2 = 2*math.pi*i/fogak_szama + math.pi/fogak_szama
    a3 = 2*math.pi*(i+1)/fogak_szama - math.pi/fogak_szama
    a4 = 2*math.pi*(i+1)/fogak_szama + math.pi/fogak_szama
    p1 = (r_tip*math.cos(a1), r_tip*math.sin(a1), -fogaskerek_vastagsag/2)
    p2 = (r_tip*math.cos(a2), r_tip*math.sin(a2), -fogaskerek_vastagsag/2)
    p3 = (r_tip*math.cos(a3), r_tip*math.sin(a3), -fogaskerek_vastagsag/2)
    p4 = (r_tip*math.cos(a4), r_tip*math.sin(a4), -fogaskerek_vastagsag/2)
    p5 = (r_root*math.cos(a1), r_root*math.sin(a1), -fogaskerek_vastagsag/2)
    p6 = (r_root*math.cos(a2), r_root*math.sin(a2), -fogaskerek_vastagsag/2)
    p7 = (r_root*math.cos(a3), r_root*math.sin(a3), -fogaskerek_vastagsag/2)
    p8 = (r_root*math.cos(a4), r_root*math.sin(a4), -fogaskerek_vastagsag/2)
    tris.append([p1, p2, p3])
    tris.append([p1, p3, p4])
    tris.append([p5, p7, p6])
    tris.append([p5, p8, p7])
    tris.append([p1, p5, p6])
    tris.append([p1, p6, p2])
    tris.append([p2, p6, p7])
    tris.append([p2, p7, p3])
    tris.append([p3, p7, p8])
    tris.append([p3, p8, p4])
    tris.append([p4, p8, p5])
    tris.append([p4, p5, p1])
center_hole = cylinder_hollow_tris(tengely_atmero + 0.2, tengely_atmero, fogaskerek_vastagsag + 1,
                                    cx=0, cy=0, cz=0, fn=24, center=True, axis='z')
for tri in center_hole:
    tris.append([tri[0], tri[2], tri[1]])
write_stl('fogaskerek_teljes.stl', tris)
write_stl('fogaskerek_alap.stl', tris)

# ===== 6. TENGELY (X tengely) =====
tris = []
tengely_hossz = box_length + 10
tris.extend(cylinder_tris(tengely_atmero, tengely_hossz,
                           cx=0, cy=0, cz=0, fn=24, center=True, axis='x'))
write_stl('tengely.stl', tris)

# ===== 7. TENGELYKEREKEK (fogaskerekek a tengelyen, henger hajtása) =====
# Két tengelykerék: bal és jobb oldalon a hengeren (X = ±(henger_hossz/2 + 5))
for side_name, side_x in [('bal', -henger_hossz/2 - 5), ('jobb', henger_hossz/2 + 5)]:
    tris = []
    fg_modul = 0.8
    fg_fogak = 12
    r_p = fg_fogak * fg_modul / 2
    r_a = fg_modul
    r_d = 1.25 * fg_modul
    r_t = r_p + r_a
    r_r = r_p - r_d
    fg_vastag = 6
    for i in range(fg_fogak):
        a1 = 2*math.pi*i/fg_fogak - math.pi/fg_fogak
        a2 = 2*math.pi*i/fg_fogak + math.pi/fg_fogak
        a3 = 2*math.pi*(i+1)/fg_fogak - math.pi/fg_fogak
        a4 = 2*math.pi*(i+1)/fg_fogak + math.pi/fg_fogak
        p1 = (r_t*math.cos(a1), r_t*math.sin(a1), -fg_vastag/2)
        p2 = (r_t*math.cos(a2), r_t*math.sin(a2), -fg_vastag/2)
        p3 = (r_t*math.cos(a3), r_t*math.sin(a3), -fg_vastag/2)
        p4 = (r_t*math.cos(a4), r_t*math.sin(a4), -fg_vastag/2)
        p5 = (r_root*math.cos(a1), r_root*math.sin(a1), -fg_vastag/2)
        p6 = (r_root*math.cos(a2), r_root*math.sin(a2), -fg_vastag/2)
        p7 = (r_root*math.cos(a3), r_root*math.sin(a3), -fg_vastag/2)
        p8 = (r_root*math.cos(a4), r_root*math.sin(a4), -fg_vastag/2)
        tris.append([p1, p2, p3])
        tris.append([p1, p3, p4])
        tris.append([p5, p7, p6])
        tris.append([p5, p8, p7])
        tris.append([p1, p5, p6])
        tris.append([p1, p6, p2])
        tris.append([p2, p6, p7])
        tris.append([p2, p7, p3])
        tris.append([p3, p7, p8])
        tris.append([p3, p8, p4])
        tris.append([p4, p8, p5])
        tris.append([p4, p5, p1])
    hole = cylinder_hollow_tris(tengely_atmero + 0.2, tengely_atmero, fg_vastag + 1,
                                 cx=0, cy=0, cz=0, fn=24, center=True, axis='z')
    for tri in hole:
        tris.append([tri[0], tri[2], tri[1]])
    # eltolás X irányba
    moved = []
    for tri in tris:
        new_tri = []
        for v in tri:
            new_tri.append((v[0] + side_x, v[1], v[2]))
        moved.append(new_tri)
    write_stl(f'tengelykerek_{side_name}.stl', moved)

# ===== 8. KURBLI =====
tris = []
kar_hossz = kurbli_hossz
kar_vastag = kurbli_vastagsag
markolat_atmero = 8
markolat_hossz = 15
# kar töve (X irányban a tengelyen)
tris.extend(box_tris(-kar_vastag/2, 0, -kar_vastag/2,
                      kar_vastag/2, kar_hossz, kar_vastag/2))
# markolat a végét
tris.extend(cylinder_tris(markolat_atmero, markolat_hossz,
                           cx=0, cy=kar_hossz + markolat_hossz/2, cz=0, fn=24, center=True, axis='y'))
# tengely lyuk a karban (Y irányban)
hole = cylinder_hollow_tris(tengely_atmero + 0.3, tengely_atmero, kar_vastag + 1,
                             cx=0, cy=kar_vastag/2, cz=0, fn=24, center=True, axis='y')
for tri in hole:
    tris.append([tri[0], tri[2], tri[1]])
write_stl('kurbli.stl', tris)

print('\n=== ÖSSZES ALKATRÉSZ KÉSZ (V2) ===')
print('1. doboz_alja.stl')
print('2. doboz_fedo.stl')
print('3. henger_tuskekkel.stl (X tengely, tüskék = fésűfog X pozíciók, dallam szögben)')
print('4. fesu.stl')
print('5. fogaskerek_teljes.stl')
print('6. tengely.stl (X tengely)')
print('7. tengelykerek_bal.stl')
print('8. tengelykerek_jobb.stl')
print('9. kurbli.stl')
print(f'\nFésűfog X pozíciók: {[round(x,1) for x in fesu_fog_x]} mm')
print(f'Henger középpont: Y={cy_henger}, Z={cz_henger}')
print(f'Tüskék szögbeli pozíciói: {tuske_szogek}°')
print(f'Kinyomás szög (90°) helyén tüské teteje Z={cz_henger + henger_atmero/2 + tuske_magassag:.1f} mm')
print(f'Fésű fog teteje Z≈{fesu_alap_vastag + 1.5} mm')
