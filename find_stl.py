import os
print('Jelenlegi mappa:', os.getcwd())
print('\nMappa tartalma:')
for f in os.listdir('.'):
    print('  ' + f)
print('\nSTL fájlok keresése:')
for root, dirs, files in os.walk('.'):
    for f in files:
        if f.endswith('.stl') or f.endswith('.STL'):
            print('  ' + os.path.join(root, f))