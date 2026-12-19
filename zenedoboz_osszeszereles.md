# Zenedoboz 1:1 - Összeszerelési útmutató

## Részek listája (9 STL)
1. doboz_alja.stl - doboz alsó része
2. doboz_fedo.stl - doboz fedője
3. henger_tuskekkel.stl - henger a tüskékkel (X tengely)
4. fogas_kar.stl - fogaskerék a henger meghajtásához
5. tengely.csapo.stl - tengely csapója/fixálása
6. fesu_1.stl - fésűfogak 1. csoport
7. fesu_2.stl - fésűfogak 2. csoport
8. fesu_3.stl - fésűfogak 3. csoport
9. fesu_4.stl - fésűfogak 4. csoport

## Szükséges alkatrészek (nem nyomtatott)
- M3 x 10 mm csavarak (4 db) - dobozösszekötés
- M3 anyanyák (4 db)
- 6 mm átmérőjű golyócsapágy (2 db) - henger tengelyhez
- 3 mmvastagságú acélrúd - tengely
- Rugó a fogaskerék visszahúzásához
- Ragasztó (opcionális, a fésűfogak rögzítésére)

## Összeszerelés sorrendje

### 1. Henger szerelése
- Nyomd be a 2 db 6 mm golyócsapágyat a doboz_alja és doboz_fedo megfelelő lyukaiba
- Helyezd be a henger_tuskekkel.stl-t a csapágyak közé, tengelyen át
- Rögzítsd a tengely.csapo.stl-t a tengely végét

### 2. Meghajtás
- Taposd rá a fogas_kar.stl-t a tengely egyik végére
- Ellenőrizd, hogy a fogaskerék szabadon forg, de nem jön le

### 3. Fésűfogak rögzítése
- A 4 fésű rész (fesu_1-4.stl) összesen 396 fogat tartalmaz
- Helyezd őket a doboz_alja fésűtartó részeibe
- A tüskék X pozíciói (-10.8...10.8) pontosan az X felett vannak
- Ha kell, rögzítsd ragasztóval vagy béllal

### 4. Doboz bezárása
- Tedd rá a doboz_fedo.stl-t
- Csavard össze 4 M3 csavarrral

## Ellenőrzés nyomtatás után
- [ ] Henger szabadon forg a csapágyakban
- [ ] Tüskék nem érnek a fésűfogakba forgásnél
- [ ] Fogaskerék fogai belemennek a henger fogasába
- [ ] Doboz elemek illeszkednek széllen nélkül

## Dallam teszt
- A hangok: C5, E5, G5, C6 (fájlokban: hang_C5.wav, hang_E5.wav, hang_G5.wav, hang_C6.wav)
- Forogasd kézzel a hengert, hallgasd a dallamot

## Hibaelhárítás
- Ha a tüskék csikorgatnak: csiszold a tüskék csúcsát
- Ha a fésű nem szól: ellenőrizd a fésűfogak szabadságát, hajlítsd kissé
- Ha a henger nem forg könnyen: ellenőrizd a csapágyakat, kenj be vaselint