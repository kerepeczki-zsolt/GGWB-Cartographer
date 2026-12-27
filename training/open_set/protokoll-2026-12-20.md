# Protokoll — ismeretlen-elutasítás osztályonkénti konformális küszöbbel (2026-12-20)

Rögzítve a mérés futtatása előtt. Aktív állás: 41/63 pipa; fő típus
19/23 jó (8 bizonyított, 11 kísérleti), 3 kérdőjel, 1 X; aktív
alpopuláció 22/40 jó kísérleti szinten, bizonyított 0, 7 kérdőjel,
11 X; 8 sor ✓* lezárt, kevés anyag, külön számolva. A/B csomag
alkalmazva, C definíció nincs rögzítve. Ebben a körben új szint nem
adható.

## Új módszerkérdés

A széles G1 testvér-őr változatlan marad. Csak az elfogadási küszöb
számítása változik: az eddigi tapasztalati kvantilis helyett
osztályonkénti, véges mintára korrigált split-konformális küszöböt
használunk. Ez nem a korábban elvetett szűk testvér-őr és nem finom
fizikai jellemzők ismétlése.

Egyszerűen: minden jósolt osztálynál a validációs ismert pontszámok
közül nem a nyers százalékos vágást vesszük, hanem a minta
darabszámát is figyelembe vevő, egy lépéssel óvatosabb
rangsorszámot. Ha egy osztályból kevés validációs eset van, a küszöb
nem tesz úgy, mintha a százalék pontosan ismert lenne.

Pontosan: elfogadási cél `a`, hibacél `alpha = 1-a`, validációs
darabszám `n`. A küszöb a rendezett validációs pontszámok
`k = ceil((n+1)*alpha)`-adik legkisebb eleme, `k`-t 1 és `n` közé
vágva. Elfogadás, ha a meta-pontszám legalább a küszöb. Kevesebb
mint 20 validációs esetű jósolt osztálynál változatlanul az összes
validációs pontszám adja a küszöböt, ugyanazzal a képlettel.
Kockázatos osztálynál `a = névleges szint - delta`, más osztálynál
`a = névleges szint`.

## Ágak és választás

- Kontroll: G1 széles testvér-őr tapasztalati küszöbbel, változatlan
  T3-lánc, magok, névleges szint-, kockázatososztály- és
  delta-választás. Várható reprodukció: 611/970 = 63,0% elutasítás,
  83,1% ismert felismerés, 16,2% magas bizalmú elfogadott ismeretlen.
- Fő ág: G1 széles testvér-őr konformális küszöbbel. Névleges szint,
  kockázatos osztályok és delta ugyanazzal a szabállyal, csak belső
  körökön választva, de minden belső kiértékelés konformális
  küszöbbel történik. Delta-rács {0; 0,01; 0,02; 0,03}; megengedett,
  ha belső ismert-romlás legfeljebb 1,0 százalékpont és belső magas
  bizalmú arány nem nő; megengedettek közül legnagyobb belső
  elutasítás-javulás, döntetlennél kisebb delta.
- Leíró ág: G0 őr nélkül konformális küszöbbel, névleges szint belső
  körökön választva. Siker ebből önmagában nem mondható ki.

Elsődleges pont minden ágban 95%-os elfogadási cél és
osztályküszöb. Anyag: ugyanaz a helyi LOCO 20 kör, 970 ismeretlen és
8170 ismert teszt-döntés, adaptív anyag, érintetlen teszt nincs.

## Döntési szabály és kapu

A konformális G1 akkor érdemi adaptív javulás, ha a tapasztalati G1
kontrollhoz képest egyszerre teljesül:

1. elutasítás legalább +1,0 százalékpont;
2. ismert felismerés romlása legfeljebb 0,5 százalékpont;
3. magas bizalmú elfogadott ismeretlen aránya nem nő.

Ha nem teljesül, az irányt ebben a formában elvetjük, és a széles G1
tapasztalati küszöbbel marad irányadó. Kapu változatlan: elutasítás
legalább 95%, ismert felismerés legalább 90%, magas bizalmú
elfogadott ismeretlen legfeljebb 2%. Adaptív eredmény szintet nem ad.

## Szivárgás és határok

Küszöb csak validációs ismert pontszámokból; névleges szint,
kockázatos osztály és delta csak belső körökből; mért kör és belső
csoport kizárása változatlan; szigorú jósoltosztály-kizárás
változatlan. Csak meglévő helyi anyag. Csak meglévő helyi anyag.

## Webes diagnosztika-audit

Ugyanebben a körben, sorban ellenőrizzük a webes diagnosztika és
állapotjelölés összhangját az aktív 41/63 állással, a ✓* külön
jelöléssel, az ismeretlen-elutasítás adaptív korlátjával és a
bizonytalan jelölés szabályával. Csak valós eltérést javítunk helyi
fájlban, feltöltés nélkül; történeti számot nem írunk át.
