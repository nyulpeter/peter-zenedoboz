# Zenedoboz 1:1 - Nyomtatási ellenőrző lista

## Előkészületek ✓
- [x] 9 STL fájl generálva javított geometriával
- [x] Tüskék X pozíciói egyeznek a fésűfogakkal (verify_alignment.py: EGYEZNEK)
- [x] PrusaSlicer config kész (zenedoboz_slicing_config.ini)
- [x] Geometria ellenőrzve (stl_geometria_ellenorzo_v2.py)

## Nyomtatandó részek (9 db)
1. doboz_alja.stl (408 háromszög) - PETG, 0.2mm, 20% infill
2. doboz_fedo.stl (24 háromszög) - PETG, 0.2mm, 15% infill
3. henger_tuskekkel.stl - PETG, 0.15mm, 100% infill (kritikus: tüskék)
4. fogas_kerekek.stl - PETG, 0.15mm, 100% infill
5. tengely.stl - PETG, 0.15mm, 100% infill
6. kapszul.stl - PETG, 0.2mm, 30% infill
7. kar.stl - PETG, 0.2mm, 30% infill
8. fesu.stl - PETG, 0.15mm, 100% infill (kritikus: fogak)
9. alaplap.stl - PETG, 0.2mm, 30% infill

## Anyag: PETG (hőállóság, merevség a tüskékhez/fogakhoz)
## Nyomtató: Prusa MK3S+ / Mini+
## Vágás: PrusaSlicer → betölteni a .ini configot → STL-ek import → vágás → G-code SD kártyára

## Összeszerelés utáni tesztek
- [ ] Henger szabadon forg a tengelyen
- [ ] Tüskék meghúzzák a fésűfogakat (hang teszt)
- [ ] Kapszul rögzíti a hengert
- [ ] Kar elindítja a mechanizmust
- [ ] Dallam felismerhető (C5-E5-G5-C6)

## Ha nem működik: visszajelzés → stl_keszito_javitott_v5.py paraméterek módosítása → új STL → újranyomtatás
## Fizikai nyomtatásnál tesztelendő pontok
- [ ] Első réteg beállítása: 0.2mm, lassabb sebesség a henger alapjához
- [ ] Tüskék nyomtatása: 1.0mm szélesség, 1.2mm magasság - ellenőrizni, hogy nem törnek el a support nélküli nyomatásnál
- [ ] Fésűfogak: 1.2mm vastag, 18-7mm hosszú - rugalmasság tesztelése (nyomtatás utáni hajlítás)
- [ ] Tüskék és fogak játék: 0.1-0.2mm rést tesztelni, ha a tüskék nem csapkodnak be
- [ ] Henger tengelybefogadás: 6mm átmérő, csavart vagy beillesztett tengely
- [ ] Doboz falvastagság: 3mm, szigorú dimenziók a fogazathoz
- [ ] Dallam teszt: C5-E5-G5-C6 (4 hang) mechanikus visszhang

## Anyag javaslat
- PLA: könnyű nyomtatás, de tüskék törékenyek
- PETG: jobb rugalmasság a fésűfogakhoz, nehezebb a tüskék
- TPU 95A: rugalmas fogak, de tüskék nem elég szilárdak

## Ha a tüskék törnek: vastagítani 1.5mm-re, vagy kerekíteni a sarkokat
## Ha a fogak nem hangoznak: hosszabbítani, vékonyítani a csúcs felé (taper)
## Ha a henger nem fordul: tengelyállás, csúszás - flattened tengely vagy csavart rögzítés