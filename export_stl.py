import json
import math
import struct

def write_stl_binary(filename, triangles):
    """triangles: lista [(v1, v2, v3), ...] ahol v = (x, y, z) méterben"""
    with open(filename, 'wb') as f:
        f.write(b'\x00' * 80)  # header
        f.write(struct.pack('<I', len(triangles)))  # triangle count
        for v1, v2, v3 in triangles:
            # normal (kiszámolt)
            u = (v2[0]-v1[0], v2[1]-v1[1], v2[2]-v1[2])
            v = (v3[0]-v1[0], v3[1]-v1[1], v3[2]-v1[2])
            nx = u[1]*v[2] - u[2]*v[1]
            ny = u[2]*v[0] - u[0]*v[2]
            nz = u[0]*v[1] - u[1]*v[0]
            norm = math.sqrt(nx*nx + ny*ny + nz*nz)
            if norm > 0:
                nx, ny, nz = nx/norm, ny/norm, nz/norm
            else:
                nx, ny, nz = 0.0, 0.0, 1.0
            f.write(struct.pack('<fff', nx, ny, nz))
            f.write(struct.pack('<fff', *v1))
            f.write(struct.pack('<fff', *v2))
            f.write(struct.pack('<fff', *v3))
            f.write(struct.pack('<H', 0))  # attribute byte count

def box_triangles(x, y, z, sx, sy, sz):
    """Doboz csúcsok és háromszögek (középpontból, méterben)"""
    hx, hy, hz = sx/2, sy/2, sz/2
    v = [
        (x-hx, y-hy, z-hz), (x+hx, y-hy, z-hz), (x+hx, y+hy, z-hz), (x-hx, y+hy, z-hz),
        (x-hx, y-hy, z+hz), (x+hx, y-hy, z+hz), (x+hx, y+hy, z+hz), (x-hx, y+hy, z+hz)
    ]
    faces = [
        (0,1,2), (0,2,3),  # bottom
        (4,7,6), (4,6,5),  # top
        (0,4,5), (0,5,1),  # front
        (1,5,6), (1,6,2),  # right
        (2,6,7), (2,7,3),  # back
        (3,7,4), (3,4,0),  # left
    ]
    return [(v[i], v[j], v[k]) for i,j,k in faces]

def cylinder_triangles(x, y, z, r, h, axis='y', segments=32):
    """Henger háromszögei (középpontból, tengely mentén)"""
    tris = []
    for i in range(segments):
        a1 = 2*math.pi*i/segments
        a2 = 2*math.pi*(i+1)/segments
        c1 = math.cos(a1)*r
        s1 = math.sin(a1)*r
        c2 = math.cos(a2)*r
        s2 = math.sin(a2)*r
        if axis == 'y':
            # y tengely mentén
            p1 = (x+c1, y-h/2, z+s1)
            p2 = (x+c2, y-h/2, z+s2)
            p3 = (x+c2, y+h/2, z+s2)
            p4 = (x+c1, y+h/2, z+s1)
            center_bottom = (x, y-h/2, z)
            center_top = (x, y+h/2, z)
        elif axis == 'x':
            p1 = (x-h/2, y+c1, z+s1)
            p2 = (x-h/2, y+c2, z+s2)
            p3 = (x+h/2, y+c2, z+s2)
            p4 = (x+h/2, y+c1, z+s1)
            center_bottom = (x-h/2, y, z)
            center_top = (x+h/2, y, z)
        else:  # z
            p1 = (x+c1, y+s1, z-h/2)
            p2 = (x+c2, y+s2, z-h/2)
            p3 = (x+c2, y+s2, z+h/2)
            p4 = (x+c1, y+s1, z+h/2)
            center_bottom = (x, y, z-h/2)
            center_top = (x, y, z+h/2)
        # side quads -> 2 triangles
        tris.append((p1, p2, p3))
        tris.append((p1, p3, p4))
        # bottom cap
        tris.append((center_bottom, p2, p1))
        # top cap
        tris.append((center_top, p3, p4))
    return tris

def cone_triangles(x, y, z, r, h, axis='y', segments=16, rotation=0):
    """Kúp háromszögei (alap középpontja x,y,z, magasság h a tengely mentén)"""
    tris = []
    rot = math.radians(rotation)
    for i in range(segments):
        a1 = 2*math.pi*i/segments + rot
        a2 = 2*math.pi*(i+1)/segments + rot
        c1 = math.cos(a1)*r
        s1 = math.sin(a1)*r
        c2 = math.cos(a2)*r
        s2 = math.sin(a2)*r
        if axis == 'y':
            apex = (x, y+h/2, z)
            p1 = (x+c1, y-h/2, z+s1)
            p2 = (x+c2, y-h/2, z+s2)
            center = (x, y-h/2, z)
        elif axis == 'x':
            apex = (x+h/2, y, z)
            p1 = (x-h/2, y+c1, z+s1)
            p2 = (x-h/2, y+c2, z+s2)
            center = (x-h/2, y, z)
        else:
            apex = (x, y, z+h/2)
            p1 = (x+c1, y+s1, z-h/2)
            p2 = (x+c2, y+s2, z-h/2)
            center = (x, y, z-h/2)
        tris.append((apex, p2, p1))  # side
        tris.append((center, p1, p2))  # base
    return tris

def sphere_triangles(x, y, z, r, segments=12):
    """Gömb háromszögei (egyszerűsített)"""
    tris = []
    for i in range(segments):
        lat1 = math.pi*(-0.5 + i/segments)
        lat2 = math.pi*(-0.5 + (i+1)/segments)
        for j in range(segments*2):
            lon1 = 2*math.pi*j/(segments*2)
            lon2 = 2*math.pi*(j+1)/(segments*2)
            p1 = (x + r*math.cos(lat1)*math.cos(lon1), y + r*math.sin(lat1), z + r*math.cos(lat1)*math.sin(lon1))
            p2 = (x + r*math.cos(lat2)*math.cos(lon1), y + r*math.sin(lat2), z + r*math.cos(lat2)*math.sin(lon1))
            p3 = (x + r*math.cos(lat2)*math.cos(lon2), y + r*math.sin(lat2), z + r*math.cos(lat2)*math.sin(lon2))
            p4 = (x + r*math.cos(lat1)*math.cos(lon2), y + r*math.sin(lat1), z + r*math.cos(lat1)*math.sin(lon2))
            tris.append((p1, p2, p3))
            tris.append((p1, p3, p4))
    return tris

def main():
    with open('detailed_music_box_plan.json', 'r') as f:
        plan = json.load(f)
    
    all_tris = []
    part_tris = {}
    
    for i, elem in enumerate(plan):
        tris = []
        shape = elem['alak']
        x, y, z = elem['x'], elem['y'], elem['z']
        
        if shape == 'doboz':
            sx, sy, sz = elem['meret']
            tris = box_triangles(x, y, z, sx, sy, sz)
        elif shape == 'henger':
            r, h, _ = elem['meret']  # [r, h, r] vagy [r, h]
            axis = elem.get('fekszik', 'y')
            tris = cylinder_triangles(x, y, z, r, h, axis)
        elif shape == 'kúp':
            r, h, _ = elem['meret']
            axis = 'y'  # default
            rotation = elem.get('forgatas', 0)
            tris = cone_triangles(x, y, z, r, h, axis, rotation=rotation)
        elif shape == 'gomb':
            r = elem['meret'][0] / 2
            tris = sphere_triangles(x, y, z, r)
        else:
            print(f'Ismeretlen alak: {shape}')
            continue
        
        part_tris[f'part_{i}_{shape}'] = tris
        all_tris.extend(tris)
    
    # Teljes modell STL
    write_stl_binary('music_box_full.stl', all_tris)
    print(f'Teljes modell: {len(all_tris)} háromszög -> music_box_full.stl')
    
    # Egyéni rész STL-ek (opcionális)
    for name, tris in part_tris.items():
        write_stl_binary(f'{name}.stl', tris)
        print(f'  {name}: {len(tris)} háromszög')
    
    print('Kész.')

if __name__ == '__main__':
    main()