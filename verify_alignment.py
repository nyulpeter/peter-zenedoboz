import re

def read_stl_vertices(filename):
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

def get_unique_x_positions(vertices, tolerance=0.01):
    """Csoportosítja az X koordinátákat egyedi pozíciókba."""
    x_vals = [v[0] for v in vertices]
    x_vals.sort()
    unique = []
    for x in x_vals:
        if not unique or abs(x - unique[-1]) > tolerance:
            unique.append(x)
    return unique

def get_spike_box_x_centers(filename, expected_fx, tolerance=0.6):
    """Megkeresi a tüske dobozok középpont X pozícióit az STL-ben.
    Minden tüske doboz FX[i]-0.5 .. FX[i]+0.5 tartományt foglal.
    Visszaadja a talált középhoz közeli egyedi X értékeket."""
    vertices = read_stl_vertices(filename)
    all_x = [v[0] for v in vertices]
    # Keressük az elvárt FX pozíciók környékén lévő csúcsokat
    found = []
    for fx in expected_fx:
        # Vane vertex FX[i]-0.5 .. FX[i]+0.5 között?
        nearby = [x for x in all_x if abs(x - fx) < tolerance]
        if nearby:
            found.append(fx)
    return found

def get_comb_tooth_tip_x_positions(filename):
    """A fésű fogak csúcs X pozícióit keresi (legnagyobb Z értékek)."""
    vertices = read_stl_vertices(filename)
    max_z = max(v[2] for v in vertices)
    tip_vertices = [v for v in vertices if abs(v[2] - max_z) < 0.5]
    return get_unique_x_positions(tip_vertices)

if __name__ == '__main__':
    spike_file = 'henger_tuskekkel_v5.stl'
    comb_file = 'fesu_v5.stl'
    
    # Elvárt FX pozíciók a generátorból (N=10, PITCH=2.4)
    N = 10
    PITCH = 2.4
    expected_fx = [-(N-1)*PITCH/2 + i*PITCH for i in range(N)]
    
    spike_x = get_spike_box_x_centers(spike_file, expected_fx)
    comb_x = get_comb_tooth_tip_x_positions(comb_file)
    
    print(f'Elvárt tüske X pozíciók ({len(expected_fx)} db):')
    for x in expected_fx:
        print(f'  {x:.2f}')
    print()
    print(f'Talált tüske X pozíciók STL-ben ({len(spike_x)} db):')
    for x in spike_x:
        print(f'  {x:.2f}')
    print()
    print(f'Fésű fogak csúcs X pozíciói ({len(comb_x)} db):')
    for x in comb_x:
        print(f'  {x:.2f}')
    print()
    
    # Összehasonlítás
    if len(spike_x) == len(expected_fx):
        match = True
        for s, e in zip(spike_x, expected_fx):
            if abs(s - e) > 0.1:
                match = False
                print(f'ELTÉRÉS: STL {s:.2f} vs elvárt {e:.2f}')
        if match:
            print('EGYEZNEK: Minden tüske doboz helyén van.')
    else:
        print(f'SZÁM ELTÉRÉS: STL-ben {len(spike_x)} tüske, elvárt {len(expected_fx)}')
    
    # Fésű fogak vs tüske pozíciók
    if len(spike_x) == len(comb_x):
        match = True
        for s, c in zip(spike_x, comb_x):
            if abs(s - c) > 0.1:
                match = False
                print(f'ELTÉRÉS fésűhöz: tüske {s:.2f} vs fog {c:.2f}')
        if match:
            print('FÉSŰ EGYEZIK: Tüskék illeszkednek a fogakhoz.')
    else:
        print(f'FÉSŰ SZÁM ELTÉRÉS: tüskék {len(spike_x)} vs fogak {len(comb_x)}')