import os, glob, re
import math

def read_ascii_stl_vertices(filename):
    vertices = []
    with open(filename, 'r') as f:
        content = f.read()
    for line in content.split('\n'):
        line = line.strip()
        if line.startswith('vertex'):
            parts = line.split()
            if len(parts) == 4:
                x, y, z = float(parts[1]), float(parts[2]), float(parts[3])
                vertices.append((x, y, z))
    return vertices

# Fésű fogak csúcsai (legmagasabb Z az adott X pozícióban)
fesu_vertices = read_ascii_stl_vertices('fesu_v5.stl')
print(f'Fésű csúcspontok száma: {len(fesu_vertices)}')

# Csoportosítás X koordináták szerint (fogak külön-külön)
fog_csucsok = {}
for x, y, z in fesu_vertices:
    # Kerekítés 0.1 mm-re a csoportosításhoz
    x_key = round(x * 10) / 10
    if x_key not in fog_csucsok:
        fog_csucsok[x_key] = {'max_z': -999, 'min_z': 999, 'y_vals': []}
    fog_csucsok[x_key]['max_z'] = max(fog_csucsok[x_key]['max_z'], z)
    fog_csucsok[x_key]['min_z'] = min(fog_csucsok[x_key]['min_z'], z)
    fog_csucsok[x_key]['y_vals'].append(y)

print('\n=== FÉSŰ FOGAK CSÚCSPOZÍCIÓI ===')
for x_key in sorted(fog_csucsok.keys()):
    d = fog_csucsok[x_key]
    y_avg = sum(d['y_vals']) / len(d['y_vals'])
    print(f'  X={x_key:6.1f}: Z_csúcs={d["max_z"]:6.2f}, Z_alap={d["min_z"]:6.2f}, Y_átlag={y_avg:6.2f}')

# Henger tüskék - keressük a kinyomás pozícióját (szög 90° = teteje)
# A tüskék dobozok, Középpontjuk a henger felületén van.
# A henger tengelye: Y=15, Z=-3.5, sugár=7
# Kinyomás szög: 90° (fent) -> Y=15, Z=3.5
# Tüske magassága 1.2, tehát tüske teteje Z=3.5+0.6=4.1

henger_vertices = read_ascii_stl_vertices('henger_tuskekkel_v5.stl')
print(f'\nHenger+tüske csúcspontok száma: {len(henger_vertices)}')

# Tüske dobozok középpontjai: keressük a Z>3.0 körüli csúcsokat (tüske teteje)
tuske_kozep = []
for x, y, z in henger_vertices:
    if z > 3.0:  # tüske teteje környéke
        tuske_kozep.append((x, y, z))

print(f'Tüske teteje közelében lévő csúcsok: {len(tuske_kozep)}')

# Csoportosítás X szerint
tuske_x_csoport = {}
for x, y, z in tuske_kozep:
    x_key = round(x * 10) / 10
    if x_key not in tuske_x_csoport:
        tuske_x_csoport[x_key] = {'zs': [], 'ys': []}
    tuske_x_csoport[x_key]['zs'].append(z)
    tuske_x_csoport[x_key]['ys'].append(y)

print('\n=== TÜSKÉK KINYOMÁSKOZI X POZÍCIÓI ===')
for x_key in sorted(tuske_x_csoport.keys()):
    d = tuske_x_csoport[x_key]
    z_max = max(d['zs'])
    z_min = min(d['zs'])
    y_avg = sum(d['ys']) / len(d['ys'])
    print(f'  X={x_key:6.1f}: Z_max={z_max:6.2f}, Z_min={z_min:6.2f}, Y_átlag={y_avg:6.2f}, pontok={len(d["zs"])}')

# Összehasonlítás
print('\n=== ÖSSZEHASONLÍTÁS (fog X vs tüske X) ===')
fog_x_set = set(sorted(fog_csucsok.keys()))
tuske_x_set = set(sorted(tuske_x_csoport.keys()))
print(f'Fésű fog X pozíciók: {sorted(fog_x_set)}')
print(f'Tüske X pozíciók (kinyomásnál): {sorted(tuske_x_set)}')
print(f'Egyezés: {fog_x_set == tuske_x_set}')
print(f'Fésűben de tüskében nincs: {fog_x_set - tuske_x_set}')
print(f'Tüskeben de fésűben nincs: {tuske_x_set - fog_x_set}')

# Y pozíciók összehasonlítása
print('\n=== Y POZÍCIÓK ===')
for x in sorted(fog_x_set):
    if x in fog_csucsok and x in tuske_x_csoport:
        fog_y = sum(fog_csucsok[x]['y_vals']) / len(fog_csucsok[x]['y_vals'])
        tuske_y = sum(tuske_x_csoport[x]['ys']) / len(tuske_x_csoport[x]['ys'])
        print(f'  X={x:6.1f}: Fog Y={fog_y:6.2f}, Tüske Y={tuske_y:6.2f}, Diff={abs(fog_y-tuske_y):.2f}')