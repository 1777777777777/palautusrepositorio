Käytin GPT-6.2 Sol -mallia OpenCoden kautta. Refaktoroin tennis koodin itse niin, että pisteytyksen ymmärtää tuntematta tenniksen sääntöjä. Agentti ei tätä ymmärtänyt:

"Normaalit pistetulokset luetellaan käsin 12 tapauksena. Korvaa haarat yhdellä pistemäärän ja nimen välisellä taulukolla (Love, Fifteen, Thirty, Forty) ja muodosta tulos hakemalla kummankin pelaajan pisteteksti samasta taulukosta."

Agentti valitti myös siitä, että "Etu- ja voittologiikka on kopioitu molemmille pelaajille."

Agentti ei siis tajunnut, miksi kirjoitin koodin tällä tavalla. Tiimikaveri ymmärtäisi paremmin kontekstin, ja palaute olisi ainakin tässä tapauksessa ehkä järkevämpää. Toki jossain isommassa projektissa ihmiseltä voisi jäädä huomaamatta jokin bugi, jonka tekoäly olisi helposti huomannut.

Pyysin agenttia korjaamaan vain yhden oikean bugin. Bugia en itse huomannut:

"Toisen pelaajan nimellä annettu piste voi kadota. Esimerkiksi TennisGame("Anna", "Pekka").won_point("Pekka") kirjasi vertailupohjassa pisteen toiselle pelaajalle, mutta nyt tulos jää tilaan Love-All. Vertaa player_name-arvoa konstruktorissa annettuihin nimiin if/elif-haaroin. Määritä tuntemattoman nimen käsittely erikseen ja lisää testi, joka antaa pisteen kummallekin pelaajalle omalla nimellään."

Tätä yhtä bugia lukuun ottamatta agentin katselmointi oli turhaa.