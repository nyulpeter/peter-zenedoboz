import os
import struct

print('Jelenlegi mappa:', os.getcwd())
print()

stl_files = [f for f in os.listdir('.') if f.endswith('.stl')]
if not stl_files:
    print('Nincs STL fájl a mappában.')
else:
    print(f'Talált STL fájlok ({len(stl_files)} db):')
    for f in sorted(stl_files):
        size = os.path.getsize(f)
        print(f'  {f}: {size} bájt')
    print()
    # Első STL fájl fejléce
    first = stl_files[0]
    print(f'--- {first} fejléc ---')
    with open(first, 'rb') as f:
        header = f.read(80)
        print(f'Header (80 bájt): {header}')
        tri_count_bytes = f.read(4)
        if len(tri_count_bytes) == 4:
            tri_count = struct.unpack('<I', tri_count_bytes)[0]
            print(f'Háromszögek száma: {tri_count}')
        else:
            print('Nem sikerült olvasni a háromszögszámot')
