# Pelaajatilastojen kyselykieli

`parse()` muuntaa merkkijonon hakuehdoksi, jonka voi antaa suoraan `Statistics.matches()`-metodille. Metodi palauttaa ehdon täyttävät pelaajat alkuperäisessä järjestyksessä.

## Syntaksi

| Ehto | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = XXX` | Pelaaja pelaa annetussa joukkueessa. | `team = nyr` |
| `<ominaisuus> >= <luku>` | Arvo on vähintään annettu luku. | `goals >= 10` |
| `<ominaisuus> < <luku>` | Arvo on aidosti pienempi kuin annettu luku. | `assists < 20` |

- Numeeriset ominaisuudet ovat `goals` (maalit), `assists` (syötöt) ja `points` (maalit + syötöt).
- Luku on kokonaisluku, esimerkiksi `0`, `10` tai `-10`. Miinusmerkki kirjoitetaan kiinni numeroihin: `goals>=-10`.
- Joukkuetunnus koostuu kirjaimista A–Z, ja sen kirjainkoko ei vaikuta hakuun: `nyr`, `NyR` ja `NYR` tulkitaan tunnukseksi `NYR`. Ominaisuuksien nimet ja avainsanat `and` ja `or` kirjoitetaan pienillä kirjaimilla.
- Vertailuoperaattorin ympärillä olevat välilyönnit ovat valinnaisia: `goals>=10` ja `goals >= 10` tarkoittavat samaa.
- `and` vaatii, että kaikki ryhmän ehdot täyttyvät. `or` vaatii, että ainakin yksi ryhmä täyttyy. **`and` sitoo vahvemmin kuin `or`.**
- Sulkeita, `not`-operaattoria, desimaalilukuja ja muita vertailuoperaattoreita ei tueta. Virheellinen tai tyhjä kysely aiheuttaa `ValueError`-poikkeuksen.

## Esimerkit

Kun `stats` on `Statistics`-olio, seuraava kysely hakee NYR:n pelaajat, joilla on vähintään 10 mutta alle 20 maalia:

```python
from query_parser import parse

matcher = parse("team = nyr and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

Esimerkkiaineistossa kysely palauttaa Alexis Lafrenièren, Jonny Brodzinskin ja Adam Foxin. Foxin 10 maalia täyttää alarajan, mutta 20 maalia ei täyttäisi ylärajaa.

Tehtävän 6 kysely hakee joko PHI:n pelaajia, joilla on vähintään 10 syöttöä ja alle 10 maalia, tai EDM:n pelaajia, joilla on vähintään 50 pistettä:

```python
matcher = parse("team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50")
```

Kaavio näyttää, miten `and`-ehdot ryhmitellään ennen `or`-yhdistämistä:

```mermaid
flowchart TD
    OR["or: vähintään yksi ryhmä täyttyy"]
    OR --> PHI["and: kaikki PHI-ryhmän ehdot"]
    OR --> EDM["and: kaikki EDM-ryhmän ehdot"]
    PHI --> P1["team = PHI"]
    PHI --> P2["assists >= 10"]
    PHI --> P3["goals alle 10"]
    EDM --> E1["team = EDM"]
    EDM --> E2["points >= 50"]
```

## Miten toteutus toimii?

```mermaid
flowchart LR
    Input["Kyselymerkkijono"] --> Tokens["Tokenisointi"]
    Tokens --> Groups["Jäsennys: and-ryhmät ja or-vaihtoehdot"]
    Groups --> Builder["QueryBuilder"]
    Builder -->|build| Matcher["Matcher-olio"]
    Matcher --> Stats["Statistics.matches"]
    Stats --> Result["Ehdot täyttävät pelaajat"]
```

1. **Tokenisointi.** Tiedoston [`src/query_parser.py`](src/query_parser.py) `_tokenize()` pilkkoo syötteen säännöllisellä lausekkeella tunnisteiksi, kokonaisluvuiksi ja operaattoreiksi. Se ohittaa välilyönnit ja hylkää tuntemattomat merkit.
2. **Jäsennys.** `_Parser` lukee yksittäiset ehdot ja kokoaa `and`-ehdoista ryhmän ennen seuraavan `or`-vaihtoehdon lukemista. Lopuksi se tarkistaa, ettei syötteeseen jäänyt ylimääräisiä tokeneita.
3. **Hakuehdon rakentaminen.** Jäsennin muuntaa joukkuetunnuksen isoiksi kirjaimiksi ja lukuarvon `int`-tyyppiseksi. Se ketjuttaa kunkin ryhmän ehdot olemassa olevan [`QueryBuilder`-luokan](src/t5.py) metodeilla `plays_in()`, `has_at_least()` ja `has_fewer_than()`. Useat ryhmät yhdistetään `one_of()`-metodilla, ja `build()` palauttaa valmiin matcher-olion.
4. **Suodatus.** [`Statistics.matches()`](src/statistics.py) kutsuu matcher-olion `test(player)`-metodia kullekin pelaajalle. Jäsennin ei siis toteuta vertailuja tai pelaajien suodatusta uudelleen.

[`src/index.py`](src/index.py) näyttää, miten `parse()` otetaan käyttöön. [Jäsentimen testit](src/tests/test_query_parser.py) kattavat muun muassa operaattorien sitovuuden, negatiiviset raja-arvot, joukkuetunnusten kirjainkoon ja virheelliset kyselyt. Testit käyttävät paikallista aineistoa eivätkä tarvitse verkkoyhteyttä.
