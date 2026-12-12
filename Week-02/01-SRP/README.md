# Ushtrimi 01 • Rezervimi i një vendi në kurs

**Qëllimi** është të zbatoni Single Responsibility Principle (SRP) duke ruajtur sjelljen e programit. Punoni në një nga tri gjuhët. Nisni me skedarin e shërbimit të rezervimit.

## Skenari

Kursi Java Advanced ka vetëm një vend të lirë dhe kushton 100 €. Ana ka planin STUDENT me 10% zbritje. Beni ka planin STANDARD dhe kërkon të njëjtin vend pasi Ana e ka zënë.

| Kërkesa | Rezultati | Pagesa e re | Vende të lira pas kërkesës |
|---|---|---|---|
| Student1 | CONFIRMED | 90 € | 0 |
| Student2 | FULL | Asnjë | 0 |

Shumat ruhen në centë. Pagesat, rezervimet dhe njoftimet regjistrohen në lista lokale. Nuk ka pagesa ose mesazhe reale. Kërkesat ekzekutohen njëra pas tjetrës.

## Ekzekutimi

Hapni terminalin në rrënjën e repository-t. Zgjidhni vetëm një bllok komandash.

### Python 3.10 ose më i ri

```bash
cd Week-02/01-SRP/Python
python main.py
python -m unittest -v
```

Nëse sistemi juaj përdor komandën python3, zëvendësoni python me python3.

## Detyra për 60 minuta

1. **10 minuta.** Nisni demonstrimin dhe testet. Shpjegoni çfarë vërteton lista e pagesave për kërkesën e Benit.
2. **10 minuta.** Financat kërkojnë një formulë tjetër për zbritjen. Sekretaria kërkon një tekst tjetër për konfirmimin. Identifikoni rreshtat që do të ndryshonin për secilën kërkesë.
3. **25 minuta.** Refaktoroni shërbimin duke grupuar vendimet që ndryshojnë për të njëjtën arsye. Ruani kontratën publike dhe rezultatet fillestare. Mos ndryshoni tarifat ose tekstin e konfirmimit në dorëzimin përfundimtar.
4. **10 minuta.** Shtoni teste për një kurs pa vende që në fillim dhe një student STANDARD që rezervon i pari. Për rastin e dytë prisni 10 000 centë. Mos hiqni testet fillestare.
5. **5 minuta.** Përgatitni commit-in dhe shpjegoni vendimin tuaj. Cili komponent e përcakton rendin e veprimeve? Çfarë ndodh nëse njoftimi dështon pas ruajtjes?

**Dorëzimi** përfshin kodin e refaktorizuar në një gjuhë, testet dhe një arsyetim të shkurtër në Pull Request. Mos ngarkoni skedarët e kompajluar.
