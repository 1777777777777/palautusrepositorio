---
description: Katselmoi koko projektin koodin
agent: plan
---

Katselmoi koko projektin koodi ja raportoi löydökset suomeksi.

## Tarkasteltavat näkökulmat

1. **Suunnitteluperiaatteet (osa 4):** Tarkastele erityisesti toisteisuutta, turhia riippuvuuksia sekä luokkien ja moduulien vastuunjakoa.
2. **Testien kattavuus ja laatu:** Arvioi testien kattavuus, luettavuus, reunatapausten testaus ja mahdolliset puutteet.
3. **Tietoturva:** Tarkista muun muassa, onko sovellus käynnistetty `debug=True`-asetuksella, onko koodissa kovakoodattuja salaisuuksia, validoidaanko käyttäjän syöte kunnolla ja onko HTTP-käsittelyssä tai selaimen päässä tietoturvaongelmia.

## Työskentelytapa

- Katselmointi kohdistuu **nykyisen työhakemiston koko projektiin**, eikä sitä saa rajata `git diff`iin tai viimeisimpiin muutoksiin.
- Muodosta ensin luettelo kaikista projektin lähdekoodi- ja testitiedostoista (nykyisen hakemiston alihakemistot `src/` ja `tests/` kaikkine tiedostoineen, mukaan lukien HTML-, CSS-, JS-, Python- ja Robot-tiedostot) ja lue sekä käy läpi niistä jokainen.
- Tee katselmointi kokonaan itse äläkä delegoi sitä aliagentille.
- Älä muuta, luo tai poista mitään tiedostoja katselmoinnin aikana.

## Raportin muoto

- Käsittele jokainen yllä mainittu näkökulma omassa osiossaan. Jos jostain näkökulmasta ei löydy huomautettavaa, kerro se perusteluineen.
- Ilmoita jokaisesta löydöksestä tiedoston polku, rivinumerot ja konkreettinen korjausehdotus.
- Luettele raportin lopussa kaikki läpikäydyt tiedostot.
